"""lst-5.9 Critic with a scripted judge: no network.

An explicit refusal raises JudgeRefused (no retry count, no update); a missing verdict
is a failing grade that raises retry_count; False and True verdicts grade as before.
"""
import sys
import types
from pathlib import Path
from types import SimpleNamespace

import pytest

CH = Path(__file__).resolve().parents[2] / "chapters/ch05"
USAGE = SimpleNamespace(total_tokens=2, prompt_tokens=1, completion_tokens=1)


def load(name="5.9"):
    kept = sys.modules.get("openai")
    sys.modules["openai"] = types.SimpleNamespace(
        OpenAI=lambda: None, LengthFinishReasonError=type("LengthFinishReasonError", (Exception,), {}))
    ns = {"__name__": f"m{name}"}
    try:
        exec(compile((CH / f"lst-{name}.py").read_text(), name, "exec"), ns)
    finally:
        sys.modules.pop("openai") if kept is None else sys.modules.__setitem__("openai", kept)
    return ns


def judged(ns, v):
    """critic_node's state, with the judge answering v: True/False, None or "refuse"."""
    if v == "refuse":
        msg = SimpleNamespace(parsed=None, refusal="I can't grade this")
    elif v is None:
        msg = SimpleNamespace(parsed=None, refusal=None)
    else:
        verdict = ns["CritiqueResult"](is_sufficient=v, feedback="f", confidence=0.9)
        msg = SimpleNamespace(parsed=verdict, refusal=None)
    ns["client"] = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(
        parse=lambda **kw: SimpleNamespace(choices=[SimpleNamespace(message=msg)], usage=USAGE))))
    return ns["AgenticState"](user_query="q", thoughts=[ns["ThoughtStep"](thought="t")])


def test_a_refusal_raises_judge_refused():
    ns = load()
    state = judged(ns, "refuse")
    before = state.model_dump()
    with pytest.raises(ns["JudgeRefused"], match="can't grade"):
        ns["critic_node"](state)
    assert state.model_dump() == before


def test_judge_refused_is_not_a_retry_signal():
    ns = load()
    assert issubclass(ns["JudgeRefused"], RuntimeError)
    assert not issubclass(ns["JudgeRefused"], (ValueError, TimeoutError))


def test_a_missing_verdict_is_a_failing_grade():
    ns = load()
    assert ns["critic_node"](judged(ns, None)) == {"retry_count": 1}


def test_a_false_verdict_fails_and_keeps_the_feedback():
    ns = load()
    u = ns["critic_node"](judged(ns, False))
    assert u["retry_count"] == 1 and "is_complete" not in u and u["thoughts"][-1].critique == "f"


def test_a_true_verdict_completes():
    ns = load()
    u = ns["critic_node"](judged(ns, True))
    assert u["is_complete"] is True and "retry_count" not in u


@pytest.mark.parametrize("budget", [1, 2, 3])
def test_missing_verdicts_exhaust_the_budget(budget):
    """Control: repeated missing verdicts reach lst-5.10's dlq route, never output."""
    pytest.importorskip("langgraph.graph")
    ns, router = load(), load("5.10")
    state = judged(ns, None)
    seen = []
    for _ in range(10):
        state = state.model_copy(update=ns["critic_node"](state))
        where = router["route_after_critique"](router["AgenticState"](
            is_complete=state.is_complete, retry_count=state.retry_count, max_attempts=budget))
        seen.append(where)
        if where != "planner":
            break
    assert seen == ["planner"] * (budget - 1) + ["dlq"] and state.retry_count == budget


def raising(ns, exc):
    ns["client"] = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(
        parse=lambda **kw: (_ for _ in ()).throw(exc))))
    return ns["AgenticState"](user_query="q", thoughts=[ns["ThoughtStep"](thought="t")])


def test_an_unparsable_verdict_is_a_failing_grade():
    """The SDK raises pydantic's ValidationError inside parse for bad JSON or missing fields."""
    from pydantic import ValidationError
    ns = load()
    try:
        ns["CritiqueResult"].model_validate_json("{bad")
    except ValidationError as e:
        err = e
    assert ns["critic_node"](raising(ns, err)) == {"retry_count": 1}


def test_a_transport_error_is_not_a_grade():
    ns = load()
    with pytest.raises(ConnectionError):
        ns["critic_node"](raising(ns, ConnectionError("down")))
