"""lst-16.9 rollout gate and lst-16.10 default policy, offline: fake clock, metrics and writes.

FULL compares green with the blue baseline pinned at the HALF gate, completes once
(terminal success), and is refused before the 100% split without a valid baseline.
Error rates are compared from counts, so the limit itself passes.
"""
import asyncio
import dataclasses
import importlib.util
import sys
from datetime import UTC, timedelta
from datetime import datetime as real_datetime
from pathlib import Path

import pytest

pytest.importorskip("httpx")
CH = Path(__file__).resolve().parents[2] / "chapters/ch16"


def load(name):
    module = f"lst_{name.replace('.', '_')}"
    spec = importlib.util.spec_from_file_location(module, CH / f"lst-{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def policies(mod):
    out = []
    for p in load("16.10").DEFAULT_ROLLOUT_POLICY:
        d = dataclasses.asdict(p) | {"phase": p.phase.value}
        out.append(mod.TrafficPolicy.model_validate(d))
    return out


def snap(endpoint, n, errors, at):
    d = dict(endpoint_id=endpoint, request_count=n, error_count=errors,
             error_rate_pct=errors * 100 / n, latency_p50_ms=50.0, latency_p95_ms=100.0,
             latency_p99_ms=200.0, quality_score=0.9)
    # sampled_at is required and timezone-aware; direct gate tests use a fixed time
    return d | {"sampled_at": at or real_datetime(2026, 12, 16, tzinfo=UTC)}


class Run:
    def __init__(self, mod, metrics, pols=None):
        self.now = real_datetime(2026, 12, 16, tzinfo=UTC)
        self.writes, self.fetches, self.phase, self.sleeps = [], [], None, 0
        run = self

        class Clock(real_datetime):
            @classmethod
            def now(cls, tz=None):
                return run.now

        async def sleep(_):
            run.sleeps += 1
            if run.sleeps > 30:
                raise TimeoutError("bounded")
            run.now += timedelta(minutes=1441)

        async def fetch(endpoint, client):
            run.fetches.append((run.phase, endpoint))
            return mod.MetricSnapshot.model_validate(metrics(run, endpoint, run.phase))

        async def upsert(db, dep):
            run.phase = dep.current_phase.value
            run.writes.append((dep.status.value, dep.green_traffic_pct))

        mod.datetime = Clock
        mod.asyncio = type("A", (), {"sleep": staticmethod(sleep),
                                     "gather": staticmethod(asyncio.gather)})
        mod._fetch_metrics, mod._upsert_deployment_with_version_check = fetch, upsert
        dep = mod.ModelDeployment(tenant_id="t", training_job_id="j", harness_id="h",
                                  blue_endpoint="http://blue", green_endpoint="http://green",
                                  traffic_policy=pols or policies(mod))
        try:
            self.result = asyncio.run(mod.deploy_model(dep, db_client=object()))
        except TimeoutError:
            self.result = None


def perfect(run, endpoint, phase):
    return snap(endpoint, 200_000, 100, run.now)


def test_half_and_full_limits_are_each_two_points():
    pols = {p.phase.value: p for p in policies(load("16.9"))}
    assert pols["half"].max_error_rate_delta_pct == 2.0
    assert pols["full"].max_error_rate_delta_pct == 2.0


def test_full_policy_loads_with_zero_minutes():
    assert {p.phase.value: p for p in policies(load("16.9"))}["full"].min_duration_minutes == 0


def test_a_passing_rollout_completes_once_without_a_live_blue_arm():
    r = Run(load("16.9"), perfect)
    assert r.result is not None and r.result.status.value == "full"
    assert [s for s, _ in r.writes].count("full") == 1 and r.writes[-1] == ("full", 100.0)
    assert not any(p == "full" and "blue" in e for p, e in r.fetches)


def test_full_gate_returns_complete():
    mod = load("16.9")
    full = policies(mod)[-1]
    blue = mod.MetricSnapshot.model_validate(snap("http://blue", 200_000, 100, None))
    green = mod.MetricSnapshot.model_validate(snap("http://green", 200_000, 100, None))
    d = mod._evaluate_phase_gate(full, blue, green)
    assert (d.decision, d.to_phase) == ("complete", None)


def test_too_few_samples_is_the_only_hold():
    mod = load("16.9")
    full = policies(mod)[-1]
    blue = mod.MetricSnapshot.model_validate(snap("b", 200_000, 100, None))
    green = mod.MetricSnapshot.model_validate(snap("g", 50_000, 25, None))
    assert mod._evaluate_phase_gate(full, blue, green).decision == "hold"


@pytest.mark.parametrize("extra,decision", [(0, "advance"), (1, "rollback")])
def test_counts_pass_at_exactly_the_limit(extra, decision):
    mod = load("16.9")
    half = policies(mod)[3].model_copy(update={"min_sample_count": 10_000})
    blue = mod.MetricSnapshot.model_validate(snap("b", 10_000, 203, None))
    green = mod.MetricSnapshot.model_validate(snap("g", 10_000, 403 + extra, None))
    assert mod._evaluate_phase_gate(half, blue, green).decision == decision


def test_error_count_cannot_exceed_requests():
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        load("16.9").MetricSnapshot.model_validate(snap("b", 10, 11, None))


@pytest.mark.parametrize("fault", ["missing", "stale", "foreign"])
def test_bad_baseline_is_refused_before_the_full_split(fault):
    mod = load("16.9")

    def metrics(run, endpoint, phase):
        d = perfect(run, endpoint, phase)
        if phase == "half" and "blue" in endpoint:
            if fault == "stale":
                d["sampled_at"] = run.now - timedelta(days=30)
            elif fault == "foreign":
                d["endpoint_id"] = "http://blue-elsewhere"
        return d
    pols = [policies(mod)[-1]] if fault == "missing" else None
    r = Run(mod, metrics, pols)
    assert r.result is not None and r.result.status.value == "rolled_back"
    assert not any(pct >= 100.0 for _, pct in r.writes)
    # a stale or foreign HALF blue is refused at HALF itself, still before 100%
    want = "blue_baseline" if fault == "missing" else "metric_evidence"
    assert r.result.rollback_events[-1].trigger_metric == want
    assert not any(p == "full" for p, _ in r.fetches)


def test_a_policy_must_end_at_full():
    from pydantic import ValidationError
    mod = load("16.9")
    with pytest.raises(ValidationError, match="FULL"):
        mod.ModelDeployment(tenant_id="t", training_job_id="j", harness_id="h", blue_endpoint="b",
                            green_endpoint="g", traffic_policy=policies(mod)[:4])


# Exact counts on both arms, fail closed; strict LoRA hyperparameters


def gate_policy(mod):
    return mod.TrafficPolicy(phase="half", green_traffic_pct=50.0, min_duration_minutes=0,
                             min_sample_count=1000, max_error_rate_delta_pct=2.0,
                             max_latency_p95_delta_ms=50.0, min_quality_score_delta=-0.02)


def counted(mod, endpoint, errors, pct=None, n=100000):
    d = snap(endpoint, n, errors or 0, None)
    if errors is None:
        d.pop("error_count")
        d["error_rate_pct"] = pct
    return mod.MetricSnapshot(**d)


@pytest.mark.parametrize("green_errors, decision", [(2000, "advance"), (2001, "rollback")])
def test_exactly_two_points_passes_and_one_more_error_rolls_back(green_errors, decision):
    mod = load("16.9")
    d = mod._evaluate_phase_gate(gate_policy(mod), counted(mod, "b", 0),
                                 counted(mod, "g", green_errors))
    assert d.decision == decision


@pytest.mark.parametrize("arm", ["blue", "green", "both"])
def test_a_missing_error_count_never_passes(arm):
    mod = load("16.9")
    blue = counted(mod, "b", None, 0.0) if arm in ("blue", "both") else counted(mod, "b", 0)
    green = counted(mod, "g", None, 0.0) if arm in ("green", "both") else counted(mod, "g", 0)
    d = mod._evaluate_phase_gate(gate_policy(mod), blue, green)
    assert d.decision == "rollback" and d.reason.startswith("Missing error counts")


def test_a_pinned_blue_without_a_count_is_refused_before_full():
    mod = load("16.9")
    blue = counted(mod, "b", None, 0.0)
    dep = type("D", (), {"blue_endpoint": "b"})()
    assert "error_count" in mod._baseline_problem(dep, blue, blue.sampled_at - timedelta(1))


@pytest.mark.parametrize("bad", [dict(rank=True), dict(rank="16"), dict(rank=16.0),
                                 dict(alpha=True), dict(alpha=float("inf")),
                                 dict(alpha=float("nan"))])
def test_lora_rejects_bool_strings_and_non_finite(bad):
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        load("16.9").LoRAConfig(**bad)


@pytest.mark.parametrize("ok", [{}, dict(rank=8, alpha=16), dict(rank=64, alpha=16.5)])
def test_lora_keeps_legitimate_inputs(ok):
    lora = load("16.9").LoRAConfig
    c = lora(**ok)
    assert isinstance(c.rank, int) and c.alpha > 0
    assert lora.model_validate_json(c.model_dump_json()).model_dump() == c.model_dump()


# Strict integer counts on the wire and in the loop


@pytest.mark.parametrize("field, bad", [("error_count", True), ("error_count", False),
                                        ("error_count", "0"), ("error_count", 0.0),
                                        ("request_count", True), ("request_count", "100000"),
                                        ("request_count", 100000.0)])
def test_counts_reject_bool_string_and_float(field, bad):
    from pydantic import ValidationError
    mod = load("16.9")
    with pytest.raises(ValidationError):
        mod.MetricSnapshot.model_validate(snap("b", 100_000, 0, None) | {field: bad})


def test_counts_from_the_json_wire_still_validate():
    import json
    mod = load("16.9")
    for errors in (0, 2000):
        wire = json.loads(json.dumps(snap("g", 100_000, errors, None), default=str))
        s = mod.MetricSnapshot.model_validate(wire)
        assert (s.request_count, s.error_count) == (100_000, errors)


def test_a_bool_count_rolls_back_before_any_traffic_advances():
    mod = load("16.9")
    first = policies(mod)[0].green_traffic_pct

    def coerced(run, endpoint, phase):
        # blue False→0 would read as an improvement; blue True→1 lets green advance
        return snap(endpoint, 100_000, 0, run.now) | {"error_count": "blue" in endpoint}

    r = Run(mod, coerced)
    assert r.result is not None and r.result.status.value == "rolled_back"
    assert all(pct <= first for _, pct in r.writes[:-1])
    assert ("full", 100.0) not in r.writes


# Evidence only with reported, aware times from the right arm and window


@pytest.mark.parametrize("bad", ["absent", "naive"])
def test_sample_time_must_be_reported_and_timezone_aware(bad):
    from pydantic import ValidationError
    d = snap("b", 100_000, 0, None)
    if bad == "absent":
        d.pop("sampled_at")
    else:
        d["sampled_at"] = d["sampled_at"].replace(tzinfo=None)
    with pytest.raises(ValidationError):
        load("16.9").MetricSnapshot.model_validate(d)


@pytest.mark.parametrize("case", ["blue-stale", "blue-absent", "blue-naive", "green-stale",
                                  "green-wrong-arm"])
def test_bad_half_evidence_rolls_back_before_full(case):
    mod = load("16.9")

    def metrics(run, endpoint, phase):
        d = perfect(run, endpoint, phase)
        if phase == "half" and case.split("-")[0] in endpoint:
            if case.endswith("stale"):
                d["sampled_at"] = run.now - timedelta(days=5)
            elif case == "green-wrong-arm":
                d["endpoint_id"] = "http://blue"
            elif case == "blue-absent":
                d.pop("sampled_at")
            elif case == "blue-naive":
                d["sampled_at"] = run.now.replace(tzinfo=None)
        return d

    r = Run(mod, metrics)
    assert r.result is not None and r.result.status.value == "rolled_back"
    assert not any(pct >= 100.0 for _, pct in r.writes)


def test_stale_full_green_rolls_back_instead_of_promoting():
    mod = load("16.9")

    def metrics(run, endpoint, phase):
        d = perfect(run, endpoint, phase)
        if phase == "full" and "green" in endpoint:
            d["sampled_at"] = run.now - timedelta(days=5)
        return d

    r = Run(mod, metrics)
    assert r.result is not None and r.result.status.value == "rolled_back"
    assert r.result.rollback_events[-1].trigger_metric == "metric_evidence"
    assert ("full", 100.0) not in r.writes
