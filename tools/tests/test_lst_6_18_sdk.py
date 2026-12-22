"""lst-6.18 with the real Temporal SDK: the subclass must declare its own @workflow.run."""
from pathlib import Path

import pytest

workflow = pytest.importorskip("temporalio.workflow")
pytest.importorskip("structlog")
CH = Path(__file__).resolve().parents[2] / "chapters/ch06"


def test_high_value_saga_registers_with_both_signals():
    ns = {"__name__": "__main__"}
    for n in ("6.14", "6.18"):
        exec(compile((CH / f"lst-{n}.py").read_text(), n, "exec"), ns)
    d = workflow._Definition.must_from_class(ns["HighValueSaga"])
    assert d.run_fn is ns["HighValueSaga"].run
    assert set(d.signals) == {"approve_compensation", "reject_compensation"}
