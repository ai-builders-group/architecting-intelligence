"""Human-approved compensation in the saga (lst-6.18 over lst-6.14).

No Temporal server: temporalio and structlog are replaced by in-memory fakes inside a
private namespace (nothing is written to sys.modules), and activities are scripted.
In the earlier listings an in-flight step without a result raised AttributeError, every
approval path returned None to a caller that unpacks two lists, and neither notification
had an overall bound. COMPANION_CH06_DIR points the tests at another chapters/ch06
directory.
"""

import asyncio
import logging
import os
from pathlib import Path

import pytest

pytest.importorskip("pydantic")
CH = Path(
    os.environ.get("COMPANION_CH06_DIR") or Path(__file__).resolve().parents[2] / "chapters/ch06"
)

STUBBED_IMPORTS = (
    "from temporalio import workflow, activity\n",
    "from temporalio.common import RetryPolicy\n",
    "from temporalio.exceptions import ActivityError, ApplicationError\n",
    "with workflow.unsafe.imports_passed_through():\n    import structlog\n",
)


class ActivityError(Exception):
    def __init__(self, msg="", cause=None):
        super().__init__(msg)
        self.cause = cause


class ApplicationError(Exception):
    def __init__(self, msg="", type=None):
        super().__init__(msg)
        self.type = type


class _Log:
    def __getattr__(self, _):
        return lambda *a, **k: None


class Workflow:
    """Scripted stand-in for temporalio.workflow."""

    def __init__(self):
        self.logger = logging.getLogger("lst_6_18")
        self.reset()

    def reset(self, down=(), failing=(), waits=(), during=None):
        self.down, self.failing, self.waits, self.during = (
            set(down),
            set(failing),
            list(waits),
            during,
        )
        self.calls, self.saga = [], None

    defn = staticmethod(lambda cls: cls)
    run = staticmethod(lambda fn: fn)
    signal = staticmethod(lambda fn: fn)

    async def execute_activity(self, name, args=(), **kw):
        self.calls.append((name, kw))
        if self.during and name == self.during[0]:
            self.decide(self.during[1])
        if name in self.down or name in self.failing:
            raise ActivityError(f"{name} unavailable")
        return None

    def decide(self, how):
        getattr(self.saga, f"{how}_compensation")("ops-lead")

    async def wait_condition(self, fn, timeout=None):
        if fn():
            return
        step = self.waits.pop(0)
        if step == "timeout":
            assert timeout is not None, "only the first wait may time out"
            raise TimeoutError
        self.decide(step)
        assert fn()


WF = Workflow()


def load():
    src = "\n".join((CH / f"lst-6.{n}.py").read_text(encoding="utf-8") for n in (14, 18))
    for line in STUBBED_IMPORTS:
        assert src.count(line) == 1, line
        src = src.replace(line, "")
    ns = {
        "__name__": "lst_6_18",
        "workflow": WF,
        "activity": None,
        "RetryPolicy": lambda **kw: kw,
        "ActivityError": ActivityError,
        "ApplicationError": ApplicationError,
        "structlog": type("S", (), {"get_logger": staticmethod(lambda: _Log())}),
    }
    exec(compile(src, str(CH / "lst-6.18.py"), "exec", dont_inherit=True), ns)
    return type("M", (), ns)


M = load()


def saga(*steps):
    """steps: (name, result, status); status defaults to COMPLETED."""
    defs = []
    for name, result, *status in steps:
        defs.append(
            M.SagaStep(
                name=name,
                forward_activity=f"do_{name}",
                compensate_activity=f"undo_{name}",
                result=result,
                status=status[0] if status else M.SagaStepStatus.COMPLETED,
            )
        )
    return M.SagaDefinition(saga_id="s1", steps=defs)


def unwind(definition, **script):
    WF.reset(**script)
    x = M.HighValueSaga()
    x.saga = definition
    WF.saga = x
    report = asyncio.run(x._unwind(RuntimeError("forward failed")))
    return x, report, [name for name, _ in WF.calls]


def notifications():
    return [(n, kw) for n, kw in WF.calls if n in ("notify_human", "escalate_compensation")]


def cost(usd):
    return {"cost_usd": usd}


# Exactly $10,000 compensates without approval.
def test_exactly_threshold_compensates_without_approval():
    _, report, calls = unwind(saga(("hotel", cost(4_000)), ("flight", cost(6_000))))
    assert calls == ["undo_flight", "undo_hotel"]
    assert report["status"] == "compensated"
    assert report["compensated_steps"] == ["flight", "hotel"]
    assert report["failed_compensations"] == []


# Above the threshold, an approval returns the actual lists.
def test_above_threshold_waits_then_compensates():
    _, report, calls = unwind(saga(("contract", cost(10_000.01))), waits=["approve"])
    assert calls == ["notify_human", "undo_contract"]
    assert report["status"] == "compensated" and report["compensated_steps"] == ["contract"]


# An in-flight step with no result is unknown cost.
def test_in_flight_step_without_result_needs_approval():
    _, report, calls = unwind(
        saga(("hotel", cost(10)), ("flight", None, M.SagaStepStatus.IN_FLIGHT)), waits=["approve"]
    )
    assert calls == ["notify_human", "undo_flight", "undo_hotel"]
    assert report["compensated_steps"] == ["flight", "hotel"]
    assert notifications()[0][0] == "notify_human"


# A missing or invalid cost is never summed as zero.
@pytest.mark.parametrize(
    "result",
    [
        {},
        {"cost_usd": None},
        {"cost_usd": "12"},
        {"cost_usd": True},
        {"cost_usd": float("nan")},
        {"cost_usd": float("inf")},
        {"cost_usd": -5},
        "receipt",
    ],
)
def test_missing_or_invalid_cost_needs_approval(result):
    _, report, calls = unwind(saga(("hotel", cost(10)), ("car", result)), waits=["approve"])
    assert calls[0] == "notify_human"
    assert report["status"] == "compensated"


# Both notifications carry an overall bound.
def test_both_notifications_are_bounded():
    unwind(saga(("contract", cost(50_000))), waits=["timeout", "approve"])
    sent = notifications()
    assert [n for n, _ in sent] == ["notify_human", "escalate_compensation"]
    assert all("schedule_to_close_timeout" in kw for _, kw in sent)


# Late approval after the escalation still compensates and reports it.
def test_late_approval_compensates():
    _, report, calls = unwind(saga(("contract", cost(50_000))), waits=["timeout", "approve"])
    assert calls == ["notify_human", "escalate_compensation", "undo_contract"]
    assert report["status"] == "compensated"


# A down pager is logged and the decision wait goes on.
@pytest.mark.parametrize(
    "down", [{"notify_human"}, {"escalate_compensation"}, {"notify_human", "escalate_compensation"}]
)
def test_notification_down_keeps_waiting(down):
    _, report, calls = unwind(
        saga(("contract", cost(50_000))), down=down, waits=["timeout", "approve"]
    )
    assert calls == ["notify_human", "escalate_compensation", "undo_contract"]
    assert report["status"] == "compensated" and report["compensated_steps"] == ["contract"]


# A decision that arrives while the notification fails is not lost.
def test_decision_during_failed_notification_is_kept():
    _, report, calls = unwind(
        saga(("contract", cost(50_000))), down={"notify_human"}, during=("notify_human", "approve")
    )
    assert calls == ["notify_human", "undo_contract"]
    assert report["status"] == "compensated"


# A rejection undoes nothing and stays visible as manual work, never success.
def test_rejection_is_outstanding_not_success():
    x, report, calls = unwind(
        saga(("hotel", cost(9_000)), ("contract", cost(50_000))), waits=["reject"]
    )
    assert calls == ["notify_human"]  # no undo_* call
    assert report["status"] == "manual_resolution"
    assert report["outstanding_steps"] == ["hotel", "contract"]
    assert report["compensated_steps"] == [] and report["failed_compensations"] == []
    assert all(s.status == M.SagaStepStatus.COMPLETED for s in x.saga.steps)


# After approval, a failed undo is reported as failed and escalated.
def test_failed_undo_after_approval_is_reported():
    _, report, calls = unwind(
        saga(("hotel", cost(9_000)), ("contract", cost(50_000))),
        failing={"undo_contract"},
        waits=["approve"],
    )
    assert calls == ["notify_human", "undo_contract", "escalate_to_human", "undo_hotel"]
    assert report["status"] == "compensation_failed"
    assert report["compensated_steps"] == ["hotel"]
    assert report["failed_compensations"] == ["contract"]


def test_unlisted_operator_cannot_decide():
    x = M.HighValueSaga()
    x.approve_compensation("intern")
    x.reject_compensation("intern")
    assert x.human_approved is None
    x.reject_compensation("finance-lead")
    x.approve_compensation("ops-lead")  # first decision stands
    assert x.human_approved is False


# Final-step reconciliation from lst-6.14 is unchanged: no unwind, no approval request.
def test_unknown_final_step_still_escalates_for_reconciliation():
    WF.reset(failing={"do_expense"})
    x = M.HighValueSaga()
    WF.saga = x
    definition = M.SagaDefinition(
        saga_id="s2",
        steps=[
            M.SagaStep(
                name="contract", forward_activity="do_contract", compensate_activity="undo_contract"
            ),
            M.SagaStep(
                name="expense", forward_activity="do_expense", compensate_activity="undo_expense"
            ),
        ],
    )
    report = asyncio.run(x.run(definition))
    assert report["status"] == "needs_reconciliation" and report["unresolved_step"] == "expense"
    assert [n for n, _ in WF.calls] == ["do_contract", "do_expense", "escalate_to_human"]
