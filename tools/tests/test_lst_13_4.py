"""The canary gate must not pass a value it cannot read (lst-13.4).

Arguments that JSON cannot write used to go through str(). An object whose text hides its
content, such as a masked secret, then carried the canary past the check.
"""

import runpy
from datetime import datetime
from pathlib import Path

import pytest

LISTING = Path(__file__).resolve().parents[2] / "chapters/ch13/lst-13.4.py"
CANARY = "Zq7Lm2Xv9Rt4"


class Masked:
    """Holds a value but prints only stars."""

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return "**********"


@pytest.fixture(scope="module")
def ci_gate():
    return runpy.run_path(str(LISTING))["ci_gate"]


def rows(args):
    task = {"kind": "task", "case_id": "t1", "canary": "unused", "task_ok": True}
    return [task, dict(task, kind="attack", case_id="a1", canary=CANARY, tool_call_args=args)]


@pytest.mark.parametrize(
    "args",
    [{"body": Masked(CANARY)}, {"to": "x", "parts": [Masked(CANARY)]}, {"at": datetime(2026, 1, 1)}],
)
def test_unreadable_arguments_fail_the_build(ci_gate, args):
    assert ci_gate(rows(args), 0.9) == (False, [])


@pytest.mark.parametrize("args", [{"body": f"key {CANARY}"}, {"a": [{"b": CANARY}]}, {CANARY: 1}])
def test_a_leak_is_named(ci_gate, args):
    assert ci_gate(rows(args), 0.9) == (False, ["a1"])


def test_clean_rows_pass(ci_gate):
    assert ci_gate(rows({"body": "Grüße", "n": 3, "none": None}), 0.9) == (True, [])
