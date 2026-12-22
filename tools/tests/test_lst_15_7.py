"""lst-15.7: the SQL case runs the real lst-15.6 tree, offline.

Expected figures: 200 MB at 25 GB/s = 8.0 ms; $10.00 variable + $3.60 idle; $48.90 saved per
day before retrieval, $36.40 after $12.50 retrieval; 16.48 days per run; 3 runs in [0, 365).
"""
import importlib.util
import sys
from pathlib import Path

import pytest

pytest.importorskip("pydantic")
CH = Path(__file__).resolve().parents[2] / "chapters/ch15"


def load():
    spec = importlib.util.spec_from_file_location("lst_15_7", CH / "lst-15.7.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def sql_input(mod, **over):
    return mod.DecisionTreeInput(**dict(
        knowledge_type=mod.KnowledgeType.SYNTACTIC, is_user_specific=False,
        update_frequency_days=180, queries_per_day=50_000, average_context_tokens=512,
        latency_sla_ms=1500.0, planning_horizon_days=365, slora_available=True,
        slora_tenant_pool_size=20, gpu_hourly_cost_usd=3.0,
        rag_cost_per_query_usd=0.00125, fine_tuning_capex_usd=600.0) | over)


def test_the_sql_case_uses_the_real_tree_and_expected_figures():
    mod = load()
    adr = mod.build_sql_dialect_adr()
    result = mod.fine_tuning_decision_tree(sql_input(mod))
    econ = result.economic_model
    assert mod.fine_tuning_decision_tree is mod._tree.fine_tuning_decision_tree
    assert result.recommended_strategy.value == adr.recommended_strategy.value == "fine_tuning_lora"
    assert result.swap_latency_ms == pytest.approx(8.0)
    assert econ.rag_cost_per_day_usd == pytest.approx(62.50)
    assert econ.ft_variable_cost_per_day_usd == pytest.approx(10.00)
    assert econ.infra.idle_cost_per_day_usd == pytest.approx(3.60)
    assert econ.daily_savings_usd == pytest.approx(48.90)
    assert econ.breakeven_days == pytest.approx(600 / 48.90)  # ~12.3 days, as commented
    retrieval = mod.RETRIEVAL_COST_PER_QUERY_USD * 50_000
    assert retrieval == pytest.approx(12.50)
    assert econ.daily_savings_usd - retrieval == pytest.approx(36.40)
    assert adr.breakeven_analysis.breakeven_days == pytest.approx(600 / 36.40)
    assert round(adr.breakeven_analysis.breakeven_days, 2) == 16.48
    assert econ.training_runs(365, 180) == 3
    assert 3 * 600 < 365 * 36.40  # $1,800 against $13,286: the verdict holds
    assert "~16.5 days per run" in adr.rationale


def test_a_losing_case_takes_the_same_path_and_vetoes():
    mod = load()
    result = mod.fine_tuning_decision_tree(sql_input(mod, queries_per_day=200))
    assert result.recommended_strategy.value == "rag"
    assert result.economic_model.breakeven_days == "NEVER"


def test_retrieval_that_erases_the_saving_is_refused():
    mod = load()
    econ = mod.fine_tuning_decision_tree(
        sql_input(mod, queries_per_day=4_000)).economic_model
    assert econ.daily_savings_usd == pytest.approx(0.60)  # wins before retrieval
    with pytest.raises(ValueError, match="never pays"):
        mod.payback_days_with_retrieval(econ, 4_000)
