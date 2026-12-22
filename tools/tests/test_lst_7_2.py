"""lst-7.2/7.4 admission and lst-7.6/7.9 approved snapshot, offline.

A review a hard risk rule requires skips only the confidence test; it still takes a
rate token and needs a free slot, and is denied (never autonomous) when either is missing.
Each Step's expected version is hashed; 7.9 runs a deep copy taken at the comparison.
"""
import asyncio
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

CH = Path(__file__).resolve().parents[2] / "chapters/ch07"


def run(name, **env):
    ns = {"__name__": f"m{name}", **env}
    exec(compile((CH / f"lst-{name}.py").read_text(), name, "exec"), ns)
    return ns


def controller(tokens=5):
    c = run("7.2")["AdmissionController"](max_concurrent_reviews=5, reviews_per_hour=0.0)
    c.bucket.tokens = tokens
    return c


def test_an_ordinary_confident_item_is_not_escalated():
    assert controller().should_admit_escalation(0.99, 0.80) is False


def test_an_ordinary_unsure_item_takes_a_token():
    c = controller()
    assert c.should_admit_escalation(0.5, 0.80) is True and c.bucket.tokens == 4


def test_a_mandatory_review_skips_only_the_confidence_test():
    c = controller()
    assert c.should_admit_escalation(0.99, 0.80, mandatory=True) is True and c.bucket.tokens == 4


def test_a_sixth_mandatory_review_against_five_tokens_is_refused():
    c = controller()
    got = [c.should_admit_escalation(0.99, 0.80, mandatory=True) for _ in range(6)]
    assert got == [True] * 5 + [False]


def node(tokens, slot):
    asked = []

    async def admit(ask, proposal, timeout):
        asked.append(proposal)
        return slot

    ns = run("7.4", ApprovalDecision=object, AgentState=object, AdmissionController=object,
             admit=admit, ask_human=None)
    state = NS(confidence=0.99, escalation_threshold=0.80, mandatory_review=True, proposal="p")
    return asyncio.run(ns["human_review_node"](state, controller(tokens))), asked


def test_node_sends_a_confident_mandatory_item_to_review():
    r, asked = node(5, "approved-decision")
    assert (r.status, asked) == ("answered", ["p"])


def test_node_denies_a_mandatory_item_when_tokens_run_out():
    r, asked = node(0, "approved-decision")
    assert (r.status, r.fallback_action, asked) == ("rejected", "auto_deny_high_risk", [])


def test_node_denies_a_mandatory_item_without_a_free_slot():
    r, _ = node(5, "deny")
    assert (r.status, r.reason) == ("rejected", "No review slot free")


def proposal(ns, before=3):
    step = ns["Step"](action="set", tool="t", args={"n": {"q": 1}}, before=before)
    return ns["Proposal"](proposal_id="p", tenant_id="t", agent_id="a",
                          requested_by="q", approver_ids=("r",), action="set", rationale="r",
                          state_changes=(), evidence=(), steps=(step,), confidence_score=.8,
                          entropy=0, novelty_score=.1, risk_level="low", model_id="m")


def test_the_expected_version_is_hashed_and_required():
    from pydantic import ValidationError
    ns = run("7.6")
    assert proposal(ns, 3).content_hash != proposal(ns, 4).content_hash
    with pytest.raises(ValidationError):
        ns["Step"](action="set", tool="t", args={})


@pytest.mark.parametrize("when,expect", [("none", [(1, 3)]), ("audit", [(1, 3)]), ("wait", None)])
def test_only_the_compared_snapshot_runs(when, expect):
    ns = run("7.6")
    p = proposal(ns)
    approved_hash, seen = p.content_hash, []

    def change():
        p.steps[0].args["n"]["q"] = 2

    async def ask(prop, timeout_seconds):
        if when == "wait":
            change()
        return ns["ApprovalDecision"](proposal_id="p", approved=True, approver_id="r",
                                      proposal_hash=approved_hash)

    async def record(d):
        if when == "audit":
            change()

    async def alert(*a):
        pass

    async def gen(*a):
        return p

    async def execute(step, expected):
        seen.append((step.args["n"]["q"], expected))

    ns.update(generate_proposal=gen, ask_human_sync=ask, execute_if_current=execute,
              audit_log=NS(record_approval=record, alert_mismatch=alert))
    exec(compile((CH / "lst-7.9.py").read_text(), "7.9", "exec"), ns)
    if expect is None:
        with pytest.raises(PermissionError):
            asyncio.run(ns["execute_with_approval"]([], None))
        assert seen == []
    else:
        asyncio.run(ns["execute_with_approval"]([], None))
        assert seen == expect
