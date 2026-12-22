"""Refund handoff, offline: at $101 the label alone proves nothing. The validator (lst-2.12) only
raises NeedsManager; the handoff is the route (dispatch_refund / handle_refund in lst-2.13's
companion file) that gives the case to a manager. Assert a manager received it and no refund ran."""
import json
from decimal import Decimal
from pathlib import Path

import pytest

pytest.importorskip("pydantic")
CH = Path(__file__).resolve().parents[2] / "chapters/ch02"


def load():
    ns = {"__name__": "m212h"}
    exec(compile((CH / "lst-2.12.py").read_text(), "2.12", "exec"), ns)
    exec(compile((CH / "lst-2.13.py").read_text(), "2.13", "exec"), ns)
    return ns


def raw(**over):
    d = dict(outcome="approve", order_id="o-1", refund_amount="101.00", reasoning="x" * 100,
             policy_section="A", confidence=0.9) | over
    return json.dumps(d)


class Desk:
    """Fake back office: a refund runs only if the route hands back an approved decision."""
    def __init__(self):
        self.manager, self.refunds = [], []

    def escalate(self):
        self.manager.append("case")
        return "manager"

    def execute(self, result):
        if result != "manager":
            self.refunds.append(json.loads(result)["refund_amount"])


def test_the_validator_only_raises_it_hands_nothing_to_anyone():
    ns, desk = load(), Desk()
    with pytest.raises(ns["NeedsManager"]):
        ns["RefundDecision"].model_validate_json(raw())
    assert desk.manager == [] and desk.refunds == []  # raising is not a handoff


def test_101_through_the_real_route_reaches_a_manager_and_refunds_zero():
    ns, desk = load(), Desk()
    calls = []
    result = ns["dispatch_refund"](lambda fb: calls.append(fb) or raw(), desk.escalate)
    desk.execute(result)
    assert result == "manager" and desk.manager == ["case"] and desk.refunds == []
    assert calls == [None]  # NeedsManager stops retries at once


def test_101_due_goes_to_a_manager_before_the_model_is_asked(monkeypatch):
    ns, desk = load(), Desk()
    ns["calculate_refund_amount"] = lambda order: Decimal("101.00")
    asked = []
    result = ns["handle_refund"]({"id": "o-1"}, lambda fb: asked.append(fb) or raw(), desk.escalate)
    desk.execute(result)
    assert result == "manager" and asked == [] and desk.manager == ["case"] and desk.refunds == []


def test_100_still_runs_autonomously():
    ns, desk = load(), Desk()
    ns["get_order_details"] = lambda oid: {"id": oid}
    ns["calculate_refund_amount"] = lambda order: Decimal("100.00")
    result = ns["handle_refund"](
        {"id": "o-1"}, lambda fb: raw(refund_amount="100.00"), desk.escalate)
    desk.execute(result)
    assert desk.manager == [] and desk.refunds == ["100.00"]
