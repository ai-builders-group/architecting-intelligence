"""lst-15.6 Gate 4: a horizon [0, H) with a retrain every T days charges ceil(H/T) runs.

The single-run crossover (breakeven_days) is kept; no average daily training cost is added.
"""
import math
import runpy
from pathlib import Path

import pytest

pytest.importorskip("pydantic")
LST = Path(__file__).resolve().parents[2] / "chapters/ch15/lst-15.6.py"


def decide(**kw):
    x = runpy.run_path(str(LST))
    base = dict(knowledge_type=x["KnowledgeType"].SYNTACTIC, is_user_specific=False,
                average_context_tokens=200)
    return x["fine_tuning_decision_tree"](x["DecisionTreeInput"](**(base | kw)))


FLIP = dict(update_frequency_days=180, queries_per_day=4000, gpu_hourly_cost_usd=0.05)


@pytest.mark.parametrize("horizon,lora", [(180, True), (181, False)])
def test_one_run_at_180_days_two_at_181(horizon, lora):
    r = decide(planning_horizon_days=horizon, **FLIP)
    assert (r.recommended_strategy.value == "fine_tuning_lora") is lora


def test_six_refreshes_that_lose_money_are_vetoed():
    r = decide(planning_horizon_days=1000, update_frequency_days=180, queries_per_day=1000,
               gpu_hourly_cost_usd=0.525 / 24)
    assert r.recommended_strategy.value != "fine_tuning_lora"
    assert math.isclose(r.economic_model.breakeven_days, 500 / 0.525)  # single run kept
    assert any("6 training runs" in w for w in r.warnings)


def test_the_sql_reference_case_keeps_its_verdict():
    """lst-15.7's inputs: 3 runs in 365 days still recover; one run: 600 / 48.90 days."""
    r = decide(update_frequency_days=180, queries_per_day=50_000, average_context_tokens=512,
               latency_sla_ms=1500.0, planning_horizon_days=365, slora_available=True,
               slora_tenant_pool_size=20, gpu_hourly_cost_usd=3.0,
               rag_cost_per_query_usd=0.00125, fine_tuning_capex_usd=600.0)
    assert r.recommended_strategy.value == "fine_tuning_lora"
    assert math.isclose(r.economic_model.breakeven_days, 600 / 48.9)
    assert r.economic_model.training_runs(365, 180) == 3
