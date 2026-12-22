"""lst-11.9: the circuit cooldown saturates before 2 ** n overflows a float."""
import importlib.util
import sys
from pathlib import Path

import pytest

pytest.importorskip("pydantic")
pytest.importorskip("numpy")
CH = Path(__file__).resolve().parents[2] / "chapters/ch11"


def breaker(**kw):
    # a real module: pydantic resolves the postponed annotations through sys.modules
    spec = importlib.util.spec_from_file_location("m119", CH / "lst-11.9.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["m119"] = mod
    try:
        spec.loader.exec_module(mod)
        return mod.OntologyCircuitBreaker(**kw)
    finally:
        del sys.modules["m119"]  # only this entry: other modules loaded meanwhile must stay


@pytest.mark.parametrize("n, expected", [(0, 300.0), (1, 600.0), (8, 76800.0), (9, 86400.0)])
def test_doubling_up_to_the_cap(n, expected):
    assert breaker(failure_count=n).cooldown_seconds == expected


@pytest.mark.parametrize("n", [1024, 10_000])
def test_large_failure_counts_saturate_instead_of_overflowing(n):
    b = breaker(failure_count=n)
    assert b.cooldown_seconds == 86400.0
    assert b.model_dump()["cooldown_seconds"] == 86400.0


def test_the_configured_base_and_maximum_are_kept():
    assert breaker(failure_count=2000, t_base_seconds=1e-300, t_max_seconds=1e300
                   ).cooldown_seconds == 1e300
    assert breaker(failure_count=3, t_base_seconds=10.0, t_max_seconds=1000.0
                   ).cooldown_seconds == 80.0
