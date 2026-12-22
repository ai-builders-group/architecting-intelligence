"""lst-6.5: invoke_llm bounds every attempt and the whole call, offline."""
import asyncio
from datetime import timedelta
from pathlib import Path

import pytest

workflow = pytest.importorskip("temporalio.workflow")
CH = Path(__file__).resolve().parents[2] / "chapters/ch06"


def test_invoke_llm_has_an_overall_timeout_and_three_attempts():
    ns = {"__name__": "m65"}
    exec(compile((CH / "lst-6.5.py").read_text(), "6.5", "exec"), ns)
    calls = {}

    async def fake_execute_activity(name, *a, **kw):
        calls[name] = kw
        return 0.9 if name == "call_risk_api" else "why"

    async def fake_wait_condition(fn, timeout=None):
        raise asyncio.CancelledError  # stop after the LLM call

    wf = ns["TransactionApprovalWorkflow"]()
    wf.human_decision = None
    mp = pytest.MonkeyPatch()
    mp.setattr(workflow, "execute_activity", fake_execute_activity)
    mp.setattr(workflow, "wait_condition", fake_wait_condition)
    try:
        with pytest.raises(asyncio.CancelledError):
            asyncio.run(wf.run("t1", 10.0, "m"))
    finally:
        mp.undo()
    kw = calls["invoke_llm"]
    assert kw["schedule_to_close_timeout"] == timedelta(seconds=120)
    assert kw["retry_policy"].maximum_attempts == 3
