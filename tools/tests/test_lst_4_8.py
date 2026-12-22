"""Safety-refusal exit in the escalation loop (lst-4.8).

The listing is a sketch with relative imports, so its three local imports and structlog
are replaced by in-memory stand-ins and the source runs in a private namespace (nothing
is written to sys.modules). The earlier listing had no refusal exit.
COMPANION_CH04_DIR points the tests at another chapters/ch04 directory.
"""

import asyncio
import os
from enum import Enum
from pathlib import Path

import pytest

pytest.importorskip("pydantic")
CH = Path(
    os.environ.get("COMPANION_CH04_DIR") or Path(__file__).resolve().parents[2] / "chapters/ch04"
)

LOCAL_IMPORTS = (
    "import structlog\n",
    "from .schemas import TierLevel, AgentOutput\n",
    "from .clients import ModelClient\n",
    "from .telemetry import TelemetryEmitter\n",
)


class TierLevel(Enum):
    PROCESSOR = 1
    GENERALIST = 2
    REASONER = 3


class _Log:
    def __getattr__(self, _):
        return lambda *a, **k: None


class _Telemetry:
    def emit(self, **kw):
        pass


def load():
    src = (CH / "lst-4.8.txt").read_text(encoding="utf-8")
    for line in LOCAL_IMPORTS:
        assert src.count(line) == 1, line
        src = src.replace(line, "")
    ns = {
        "__name__": "lst_4_8",
        "TierLevel": TierLevel,
        "AgentOutput": object,
        "ModelClient": object,
        "TelemetryEmitter": _Telemetry,
        "structlog": type("S", (), {"get_logger": staticmethod(lambda: _Log())}),
    }
    exec(compile(src, str(CH / "lst-4.8.txt"), "exec", dont_inherit=True), ns)
    return type("M", (), ns)


M = load()


class Client:
    def __init__(self, tier, calls, script):
        self.tier, self.calls, self.script = tier, calls, script

    async def run(self, prompt, request_id):
        self.calls.append(self.tier)
        step = self.script[len(self.calls) - 1]
        if isinstance(step, BaseException):
            raise step
        return step


def build(script, verdicts):
    """script: one output or exception per call; verdicts: output -> validator result."""
    calls, commits, backoffs = [], [], []
    clients = {t: Client(t, calls, script) for t in TierLevel}

    def validator(out):
        v = verdicts[out]
        if isinstance(v, BaseException):
            raise v
        return v

    loop = M.EscalationLoop(clients, validator)

    async def commit(output, idempotency_key):
        commits.append(output)

    async def backoff(attempt):
        backoffs.append(attempt)

    loop.commit_effects = commit
    loop._backoff = backoff
    return loop, calls, commits, backoffs


def run(loop):
    return asyncio.run(loop.run_with_escalation("p", request_id="r", intent_key="k"))


def refusal():
    return getattr(M, "SafetyRefusal", None), getattr(M.FailureType, "SAFETY_REFUSAL", None)


# A refusal reported by the validator's return value ends the run at once.
def test_returned_refusal_is_terminal():
    exc, kind = refusal()
    assert exc is not None and kind is not None
    loop, calls, commits, backoffs = build(
        ["bad", "ok"], {"bad": (False, kind), "ok": (True, None)}
    )
    with pytest.raises(exc):
        run(loop)
    assert calls == [TierLevel.PROCESSOR]  # no retry, no escalation
    assert commits == [] and backoffs == []


# A validator that raises the refusal is not logged as API_ERROR and retried.
def test_raised_refusal_is_terminal():
    exc, _ = refusal()
    assert exc is not None
    loop, calls, commits, backoffs = build(
        ["bad", "ok"], {"bad": exc("refused"), "ok": (True, None)}
    )
    with pytest.raises(exc):
        run(loop)
    assert calls == [TierLevel.PROCESSOR]
    assert commits == [] and backoffs == []


# A refusal after an escalation stops there, with no further tier.
def test_refusal_after_escalation_stops():
    exc, kind = refusal()
    assert exc is not None and kind is not None
    loop, calls, commits, _ = build(
        ["schema", "bad", "ok"],
        {
            "schema": (False, M.FailureType.SCHEMA_VIOLATION),
            "bad": (False, kind),
            "ok": (True, None),
        },
    )
    with pytest.raises(exc):
        run(loop)
    assert calls == [TierLevel.PROCESSOR, TierLevel.GENERALIST]
    assert commits == []


def test_capability_failure_advances_one_tier():
    loop, calls, commits, backoffs = build(
        ["schema", "ok"], {"schema": (False, M.FailureType.SCHEMA_VIOLATION), "ok": (True, None)}
    )
    out, meta = run(loop)
    assert out == "ok" and commits == ["ok"]
    assert calls == [TierLevel.PROCESSOR, TierLevel.GENERALIST]
    assert meta["final_tier"] == "GENERALIST" and meta["escalation_count"] == 1
    assert backoffs == []


def test_transient_timeout_retries_same_tier():
    loop, calls, commits, backoffs = build([TimeoutError(), "ok"], {"ok": (True, None)})
    out, meta = run(loop)
    assert calls == [TierLevel.PROCESSOR, TierLevel.PROCESSOR]
    assert meta["final_tier"] == "PROCESSOR" and meta["escalation_count"] == 0
    assert commits == ["ok"] and backoffs == [1]


def test_transient_verdict_retries_same_tier():
    loop, calls, commits, backoffs = build(
        ["slow", "ok"], {"slow": (False, M.FailureType.TIMEOUT), "ok": (True, None)}
    )
    out, meta = run(loop)
    assert calls == [TierLevel.PROCESSOR, TierLevel.PROCESSOR]
    assert meta["final_tier"] == "PROCESSOR" and commits == ["ok"]


def test_provider_errors_only_raise_provider_unavailable():
    loop, calls, commits, _ = build(
        [RuntimeError("503"), RuntimeError("503"), "ok"], {"ok": (True, None)}
    )
    with pytest.raises(M.ProviderUnavailable):
        run(loop)
    assert calls == [TierLevel.PROCESSOR, TierLevel.PROCESSOR] and commits == []
