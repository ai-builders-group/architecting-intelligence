"""Ch2, offline: lst-2.12 forbids undeclared fields with safety stops still first;
one confidence threshold shared by 2.10/2.13/2.14; a huge int is a format error,
not a crash. 2.13 runs after 2.12 in one namespace, as the inventory chains them."""
import json
from pathlib import Path

import pytest

pytest.importorskip("pydantic")
CH = Path(__file__).resolve().parents[2] / "chapters/ch02"


def load(edit=lambda s: s):
    ns = {"__name__": "m213"}
    exec(compile((CH / "lst-2.12.py").read_text(), "2.12", "exec"), ns)
    exec(compile(edit((CH / "lst-2.13.py").read_text()), "2.13", "exec"), ns)
    return ns


def raw(**over):
    d = dict(outcome="deny", order_id="o-1", refund_amount="0.00", reasoning="x" * 100,
             policy_section="A", confidence=0.9) | over
    return json.dumps(d)


def test_an_undeclared_field_is_a_format_error():
    ns = load()
    with pytest.raises(ns["ValidationError"]):
        ns["RefundDecision"].model_validate_json(raw(note="extra"))
    assert ns["refund_guardrail"](raw(note="extra")) is False
    assert ns["refund_guardrail"](raw()) is True


def test_a_safety_stop_still_comes_before_the_format_check():
    ns = load()
    with pytest.raises(ns["NeedsManager"]):
        ns["refund_guardrail"](raw(outcome="escalate", note="extra"))
    with pytest.raises(ns["NeedsManager"]):
        ns["refund_guardrail"](raw(confidence=0.5, note="extra"))


def test_the_floor_comes_from_exit_criteria_and_equality_passes():
    ns = load()
    assert ns["CONFIDENCE_FLOOR"] == ns["Decimal"]("0.85")
    assert ns["refund_guardrail"](raw(confidence=0.85)) is True
    with pytest.raises(ns["NeedsManager"]):
        ns["refund_guardrail"](raw(confidence=0.84))


def test_one_calibration_change_reaches_the_floor():
    old, new = "'confidence_threshold': 0.85,", "'confidence_threshold': 0.9,"
    ns = load(lambda s: s.replace(old, new, 1))
    with pytest.raises(ns["NeedsManager"]):
        ns["refund_guardrail"](raw(confidence=0.85))
    assert ns["refund_guardrail"](raw(confidence=0.9)) is True


def test_the_threshold_is_written_once_across_the_listings():
    text = "".join((CH / f).read_text() for f in ("lst-2.10.txt", "lst-2.12.py", "lst-2.13.py"))
    assert text.count("0.85") == 1
    assert "return EXIT_CRITERIA" in (CH / "lst-2.10.txt").read_text()


def test_an_oversized_integer_is_a_format_error_not_a_crash():
    ns = load()
    assert ns["refund_guardrail"]('{"confidence": ' + "9" * 4301 + "}") is False
