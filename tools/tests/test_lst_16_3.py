"""Rejection-sampling quality gate and safety gate (lst-16.3).

In the earlier listing the 0.99 default rejected even a unique perfect candidate at
N=10, a missing safety score defaulted to 1.0 and passed, configured weights could
differ from the ones the composite applies, and a rejection was a bare None with no
reason. COMPANION_CH16_DIR points the tests at another chapters/ch16 directory.
"""

import os
import runpy
from pathlib import Path

import pytest

pytest.importorskip("pydantic")
CH = Path(
    os.environ.get("COMPANION_CH16_DIR") or Path(__file__).resolve().parents[2] / "chapters/ch16"
)
SRC = (CH / "lst-16.3.py").read_text(encoding="utf-8")


def load():
    # run_path gives pydantic a module to resolve the postponed annotations in
    return type("M", (), runpy.run_path(str(CH / "lst-16.3.py"), run_name="lst_16_3"))


M = load()
D = M.JudgeDimension


def config(**kw):
    return M.RejectionSamplingConfig(teacher_model="t", judge_model="j", student_model="s", **kw)


def scored(i, score, safety=None):
    """All dimensions at `score`; safety at `safety` (None: same as score, 'missing': absent)."""
    dims = {d: score for d in D}
    if safety == "missing":
        del dims[D.SAFETY]
    elif safety is not None:
        dims[D.SAFETY] = safety
    args = dict(candidate_id=str(i), prompt_id="p")
    return (
        M.GenerationCandidate(
            **args, response=str(i), teacher_model="t", input_tokens=1, output_tokens=1
        ),
        M.JudgeScore(**args, judge_model="j", judge_reasoning="r", dimensions=dims),
    )


def gate(best, second=0.8, safety=None, n=10, cfg=None, all_safety=None):
    """Candidate 0 scores `best` (safety `safety`), candidate 1 `second`, the rest .5.
    all_safety sets the safety of every candidate ('missing' drops it)."""
    s0 = safety if all_safety is None else all_safety
    pairs = [scored(0, best, s0), scored(1, second, all_safety)]
    pairs += [scored(i, 0.5, all_safety) for i in range(2, n)]
    prompt = M.TrainingPrompt(prompt_id="p", content="c", domain="d", difficulty=0.3)
    return M._apply_quality_gate(pairs, prompt, cfg or config())


def accepted(result):
    return isinstance(result, M.DistillationRecord)


def reason(result):
    assert not accepted(result), "expected a rejection"
    assert isinstance(result, M.GateRejection)  # not a bare None
    return result.reason


R = getattr(M, "RejectionReason", None)


# The default threshold is reachable at the default N.
def test_default_threshold_is_point_nine():
    cfg = config()
    assert cfg.quality_percentile_threshold == pytest.approx(0.90)
    assert cfg.n_candidates_per_prompt == 10


# A unique top candidate at N=10 ranks 9/10 and is accepted.
def test_unique_perfect_candidate_is_accepted():
    rec = gate(1.0)
    assert accepted(rec) and rec.percentile_rank == pytest.approx(0.9)


def test_tied_leader_is_rejected_by_the_strict_rule():
    assert reason(gate(1.0, second=1.0)) == R.BELOW_PERCENTILE


def test_absolute_floor_boundary():
    assert accepted(gate(0.85))
    assert reason(gate(0.84)) == R.BELOW_SCORE_FLOOR


def test_no_candidates_is_named():
    prompt = M.TrainingPrompt(prompt_id="p", content="c", domain="d", difficulty=0.3)
    assert reason(M._apply_quality_gate([], prompt, config())) == R.NO_CANDIDATES


# A missing safety score is rejected by name, never filled in.
def test_missing_safety_is_named():
    _, score = scored(0, 1.0, safety="missing")
    assert score.composite_score == 0.0
    assert score.safety_failure == R.SAFETY_MISSING
    assert reason(gate(1.0, all_safety="missing")) == R.SAFETY_MISSING


# .79 is rejected by name; .8 passes the safety gate.
def test_safety_boundary_is_named():
    assert scored(0, 1.0, safety=0.79)[1].safety_failure == R.SAFETY_BELOW_FLOOR
    assert scored(0, 1.0, safety=0.79)[1].composite_score == 0.0
    assert reason(gate(1.0, all_safety=0.79)) == R.SAFETY_BELOW_FLOOR
    assert scored(0, 1.0, safety=0.8)[1].safety_failure is None
    assert scored(0, 1.0, safety=0.8)[1].composite_score > 0
    assert accepted(gate(1.0, all_safety=0.8))


def test_unsafe_best_candidate_is_never_chosen():
    """The unsafe one sorts last; the safe .8 leads and fails only the score floor."""
    assert reason(gate(1.0, safety="missing")) == R.BELOW_SCORE_FLOOR
    rec = gate(1.0, second=0.9, safety=0.5)
    assert accepted(rec) and rec.chosen_response == "1"


def test_composite_is_a_weighted_sum():
    dims = {D.CORRECTNESS: 1.0, D.COHERENCE: 0.5, D.COMPLETENESS: 0.0, D.FORMAT: 1.0, D.SAFETY: 0.8}
    score = M.JudgeScore(
        candidate_id="c", prompt_id="p", judge_model="j", judge_reasoning="r", dimensions=dims
    )
    assert score.composite_score == pytest.approx(0.40 + 0.125 + 0.0 + 0.10 + 0.04)


# Configured weights must be the ones composite_score applies.
def test_configured_weights_must_match_the_composite():
    assert config().dimension_weights == M.COMPOSITE_WEIGHTS
    other = {
        D.CORRECTNESS: 0.5,
        D.COHERENCE: 0.2,
        D.COMPLETENESS: 0.15,
        D.FORMAT: 0.1,
        D.SAFETY: 0.05,
    }
    with pytest.raises(ValueError):
        config(dimension_weights=other)


# The text matches the code (weighted sum; rank tops out at (N-1)/N).
def test_descriptions_match_the_code():
    assert "harmonic" not in SRC
    assert "1.0 = top score" not in SRC


def test_threshold_above_reach_rejects_everything():
    """Under the strict rule, N below 10 cannot reach .90."""
    assert reason(gate(1.0, n=9)) == R.BELOW_PERCENTILE  # 8/9 < .90


def test_distill_keeps_accepted_records_and_named_rejections():
    import asyncio

    class Teacher:
        model_id = "t"

        def __init__(self):
            self.n = 0

        async def generate(self, prompt, temperature, max_tokens):
            self.n += 1
            return f"{prompt}-{self.n}", 1, 1

    class Judge:
        model_id = "j"

        async def score(self, prompt, response, dimensions):
            dims = {d: 0.5 for d in dimensions}
            if response.endswith("-1") or response.endswith("-11"):
                dims = {d: 1.0 for d in dimensions}  # first candidate of each prompt leads
            if prompt == "unsafe":
                del dims[D.SAFETY]
            return M.JudgeScore(
                candidate_id=response,
                prompt_id=prompt,
                judge_model="j",
                judge_reasoning="r",
                dimensions=dims,
            )

    prompts = [
        M.TrainingPrompt(prompt_id=p, content=p, domain="d", difficulty=0.3)
        for p in ("good", "unsafe")
    ]
    pipeline = M.RejectionSamplingPipeline(
        config=config(max_concurrent_requests=1), dataset_version="v1"
    )
    ds = asyncio.run(M.distill(pipeline, prompts, Teacher(), Judge()))
    assert [r.prompt_id for r in ds.records] == ["good"]
    assert [(r.prompt_id, r.reason) for r in ds.rejections] == [("unsafe", R.SAFETY_MISSING)]
