import asyncio
from pathlib import Path
from types import SimpleNamespace

import pytest

pytest.importorskip("scipy")
pytest.importorskip("pydantic")
CH = Path(__file__).resolve().parents[2] / "chapters/ch09"


def load() -> SimpleNamespace:
    m: dict = {"__name__": "ch09"}
    for name in ("9.2", "9.3", "9.4"):
        path = CH / f"lst-{name}.py"
        exec(compile(path.read_text(encoding="utf-8"), str(path), "exec", dont_inherit=True), m)
    return SimpleNamespace(**m)


def page(m, *tables, conf=0.95):
    return m.PageExtraction(page_number=1, content_type="table", tables=list(tables),
                            extraction_confidence=conf, extracted_by="t")


def table(m, value=5.0, x=0.0, rows=2, by="t", kind="number"):
    cells = [m.TableCell(row_index=r, col_index=0, value=str(value), value_type=kind,
                         numeric_value=value if kind == "number" else None, confidence=0.9,
                         bbox=m.BoundingBox(x1=x, y1=r / 10, x2=x + 0.1, y2=r / 10 + 0.1))
             for r in range(rows)]
    return m.StructuredTable(table_id="t", page_number=1, cells=cells, num_rows=rows, num_cols=1,
                             table_bbox=m.BoundingBox(x1=0, y1=0, x2=1, y2=1), table_type="other",
                             extracted_by=by)


def client(p):
    async def call(image, n):
        return p.model_copy(deep=True)
    return call


def extractor(m, a, b, c, **kw):
    kw.setdefault("config", m.CascadeConfig(c_vlm=0.02))
    return m.ConsensusExtractor(client(a), client(b), client(c), **kw)


def cascade(m, a, b, c, **kw):
    return asyncio.run(extractor(m, a, b, c, **kw).extract_with_cascade(b"", 1, None))


class NoVerifier:
    def verify(self, table):
        raise AssertionError("verifier called")


def pipeline(m, a, b, c, verifier=None):
    async def reflect(*x):
        raise AssertionError("reflection called")
    return asyncio.run(m.extract_with_verification(
        b"", 1, None, extractor(m, a, b, c), verifier or m.TableVerifier(), reflect))


def test_escalation_charges_the_configured_price():
    m = load()
    r = cascade(m, page(m, table(m), conf=0.5), page(m, table(m)), page(m, table(m)))
    assert r.agreement_level == "escalated" and r.used_expensive_model
    assert r.cost_usd == pytest.approx(0.002 + 0.02)


def test_config_is_keyword_only_and_required():
    m = load()
    p = client(page(m))
    e = m.ConsensusExtractor(p, p, p, 0.1, config=m.CascadeConfig(c_vlm=0.02))
    assert (e.ambiguity_threshold, e.config.c_vlm) == (0.1, 0.02)
    with pytest.raises(TypeError):
        m.ConsensusExtractor(p, p, p, 0.1)


def test_page_with_no_table_is_agreed_and_returns_none():
    m = load()
    r = cascade(m, page(m), page(m), page(m))
    assert (r.consensus_table, r.agreement_level, r.used_expensive_model) == (None, "unanimous", False)
    assert r.cost_usd == pytest.approx(0.002)
    assert pipeline(m, page(m), page(m), page(m), NoVerifier()) is None


@pytest.mark.parametrize("c", [0.69, 0.5])
def test_no_table_at_low_confidence_reads_the_tiebreaker(c):
    m = load()
    for a, b in ((page(m, conf=c), page(m)), (page(m), page(m, conf=c))):
        r = cascade(m, a, b, page(m))
        assert (r.agreement_level, r.used_expensive_model) == ("escalated", True)
        assert r.cost_usd == pytest.approx(0.022)
        with pytest.raises(m.HumanEscalationRequired):
            pipeline(m, a, b, page(m), NoVerifier())


def test_low_confidence_is_judged_after_calibration():
    m = load()
    low = SimpleNamespace(calibrate_confidence=lambda conf, quality: 0.6)
    r = cascade(m, page(m), page(m), page(m), calibrator=low)
    assert r.agreement_level == "escalated"


def test_tiebreaker_table_after_two_empty_pages_reaches_the_human():
    m = load()
    r = cascade(m, page(m, conf=0.5), page(m), page(m, table(m, 7.0)))
    assert r.consensus_table.cells[0].value == "7.0" and r.uncertainty_score is None


@pytest.mark.parametrize("swap", [False, True])
@pytest.mark.parametrize("tiebreak", [False, True])
def test_table_from_one_model_only_reads_the_tiebreaker_and_goes_to_a_human(swap, tiebreak):
    m = load()
    one = [page(m, table(m)), page(m)]
    if swap:
        one.reverse()
    gpt = page(m, table(m, 7.0)) if tiebreak else page(m)
    r = cascade(m, *one, gpt)
    assert (r.agreement_level, r.used_expensive_model) == ("escalated", True)
    assert r.cost_usd == pytest.approx(0.022) and r.uncertainty_score is None
    assert r.consensus_table.cells[0].value == ("7.0" if tiebreak else "5.0")
    with pytest.raises(m.HumanEscalationRequired) as e:
        pipeline_with_reflection(m, *one, gpt)
    assert e.value.table_candidate is not None and e.value.consensus_uncertainty is None
    assert {x.model for x in e.value.readings} >= ({"b"} if swap else {"a"})
    assert ("tiebreaker" in {x.model for x in e.value.readings}) == tiebreak


def pipeline_with_reflection(m, a, b, c):
    async def reflect(image, t, errors):
        raise AssertionError("reflection bought for an escalated page")
    return asyncio.run(m.extract_with_verification(
        b"", 1, None, extractor(m, a, b, c), m.TableVerifier(), reflect))


@pytest.mark.parametrize("gpt_table", [False, True])
def test_no_matched_cells_goes_to_a_human_with_a_reading(gpt_table):
    m = load()
    a, b = page(m, table(m)), page(m, table(m, x=0.5))
    gpt = page(m, table(m, 7.0)) if gpt_table else page(m)
    r = cascade(m, a, b, gpt)
    assert r.agreement_level == "escalated" and r.uncertainty_score is None
    assert r.consensus_table is not None
    assert r.consensus_table.cells[0].value == ("7.0" if gpt_table else "5.0")
    with pytest.raises(m.HumanEscalationRequired):
        pipeline_with_reflection(m, a, b, gpt)


def empty(m):
    return table(m).model_copy(update={"cells": []})


def test_a_table_without_cells_is_not_a_reading():
    m = load()
    t = table(m)
    # tiebreaker, one-sided page
    for a, b in ((page(m, t), page(m)), (page(m), page(m, t))):
        r = cascade(m, a, b, page(m, empty(m)))
        assert r.consensus_table is not None and len(r.consensus_table.cells) == 2
    # tiebreaker, A and B don't match
    r = cascade(m, page(m, t), page(m, table(m, x=0.5)), page(m, empty(m)))
    assert r.consensus_table is not None and len(r.consensus_table.cells) == 2
    # first pass: cell-less against none is agreement, against a table is one-sided
    assert cascade(m, page(m, empty(m)), page(m), page(m)).agreement_level == "unanimous"
    assert cascade(m, page(m), page(m, empty(m)), page(m)).agreement_level == "unanimous"
    for a, b in ((page(m, empty(m)), page(m, t)), (page(m, t), page(m, empty(m)))):
        r = cascade(m, a, b, page(m))
        assert r.agreement_level == "escalated" and len(r.consensus_table.cells) == 2
    # a cell-less table first on the page doesn't hide the one after it
    r = cascade(m, page(m, empty(m), t), page(m, t), page(m, t))
    assert r.agreement_level == "unanimous" and len(r.consensus_table.cells) == 2


@pytest.mark.parametrize("gpt_x", [None, 0.5])
def test_disagreement_survives_a_tiebreaker_with_nothing_to_add(gpt_x):
    m = load()
    gpt = page(m) if gpt_x is None else page(m, table(m, x=gpt_x))
    a, b = page(m, table(m, 5.0)), page(m, table(m, 500.0))
    try:
        r = cascade(m, a, b, gpt)
    except Exception as error:
        pytest.fail(f"crashed: {error!r}")
    assert r.agreement_level == "escalated" and r.uncertainty_score == pytest.approx(0.99)
    assert r.consensus_table is not None and r.divergent_cells
    with pytest.raises(m.HumanEscalationRequired) as e:
        pipeline_with_reflection(m, a, b, gpt)
    assert e.value.consensus_uncertainty == pytest.approx(0.99)
    assert {(x.model, x.value) for x in e.value.readings} == {("a", "5.0"), ("b", "500.0")}


@pytest.mark.parametrize("x, y", [(100.0, 115.0), (1.0, 1.15), (10.0, 10.05), (5.0, 500.0)])
def test_a_disputed_cell_has_no_value_and_both_readings_reach_the_human(x, y):
    m = load()
    a, b = table(m, x), table(m, y)
    r = cascade(m, page(m, a), page(m, b), page(m))
    assert r.agreement_level == "escalated"
    assert [(c.value, c.value_type, c.numeric_value) for c in r.consensus_table.cells] == [("", "empty", None)] * 2
    assert r.divergent_cells == [(0, 0), (1, 0)]
    with pytest.raises(m.HumanEscalationRequired) as e:
        pipeline_with_reflection(m, page(m, a), page(m, b), page(m))
    assert {(z.model, z.value) for z in e.value.readings} == {("a", str(x)), ("b", str(y))}


def test_three_readings_are_never_combined():
    m = load()
    r = cascade(m, page(m, table(m, 100.0)), page(m, table(m, 115.0)), page(m, table(m, 115.0)))
    inputs = {"100.0", "115.0"}
    assert {c.value for c in r.consensus_table.cells} <= inputs | {""}
    assert {(z.model, z.value) for z in r.readings} == {
        ("a", "100.0"), ("b", "115.0"), ("tiebreaker", "115.0")}


def test_text_readings_that_differ_escalate():
    m = load()
    text = lambda v: table(m).model_copy(update={"cells": [
        c.model_copy(update={"value": v, "value_type": "text"}) for c in table(m).cells]})
    r = cascade(m, page(m, text("Acme Ltd")), page(m, text("Acme LLC")), page(m))
    assert r.agreement_level == "escalated" and r.uncertainty_score == 1.0


def test_equal_readings_are_kept_and_cross_footing_gets_numbers():
    m = load()
    t = table(m).model_copy(update={"cells": [
        c.model_copy(update={"numeric_value": None}) for c in table(m).cells]})
    r = cascade(m, page(m, t), page(m, t), page(m))
    assert (r.agreement_level, r.uncertainty_score, r.divergent_cells) == ("unanimous", 0.0, [])
    assert [c.numeric_value for c in r.consensus_table.cells] == [5.0, 5.0]


@pytest.mark.parametrize("bad", ["nan", "inf"])
def test_unreadable_numbers_do_not_crash(bad):
    m = load()
    n = lambda v: table(m).model_copy(update={"cells": [
        c.model_copy(update={"value": v, "numeric_value": None}) for c in table(m).cells]})
    try:
        r = cascade(m, page(m, n(bad)), page(m, n("5")), page(m))
    except Exception as error:
        pytest.fail(f"crashed: {error!r}")
    assert r.uncertainty_score == 1.0


def test_json_round_trips():
    m = load()
    for a, b in ((page(m, table(m)), page(m)), (page(m, table(m)), page(m, table(m, x=0.5))),
                 (page(m, table(m, 100.0)), page(m, table(m, 115.0))), (page(m), page(m))):
        r = cascade(m, a, b, page(m))
        assert m.ConsensusResult.model_validate_json(r.model_dump_json()) == r


def test_any_difference_escalates_at_the_default_threshold():
    m = load()
    def t(first):
        cells = [c.model_copy(update={"value": v, "numeric_value": float(v)})
                 for c, v in zip(table(m, rows=3).cells, (first, "5", "5"))]
        return table(m, rows=3).model_copy(update={"cells": cells})
    r = cascade(m, page(m, t("0.0100")), page(m, t("0.0105"), conf=0.9), page(m))
    assert 0 < r.uncertainty_score < 0.10
    assert r.consensus_table.cells[0].value == ""
    assert r.agreement_level == "escalated" and r.divergent_cells == [(0, 0)]


def test_no_comparison_fails_the_gate_by_itself(monkeypatch):
    m = load()
    ok = SimpleNamespace(verify=lambda t: SimpleNamespace(is_valid=True))
    monkeypatch.setitem(m.ConsensusExtractor.extract_with_cascade.__globals__,
                        "TableVerifier", lambda: ok)
    r = cascade(m, page(m, table(m)), page(m, table(m, x=0.5)), page(m), iou_threshold=0.0)
    assert r.agreement_level == "escalated" and r.uncertainty_score is None


def lines(m, first, conf=0.95, by="t"):
    cells = [c.model_copy(update={"value": v, "numeric_value": None})
             for c, v in zip(table(m, rows=3).cells, (first, "5", "5"))]
    return page(m, table(m, rows=3, by=by).model_copy(update={"cells": cells}), conf=conf)


@pytest.mark.parametrize("ca, cb, kept", [(0.95, 0.9, "0.0100"), (0.9, 0.95, "0.0105")])
def test_raised_threshold_keeps_the_more_confident_reading_unchanged(ca, cb, kept):
    m = load()
    r = cascade(m, lines(m, "0.0100", ca), lines(m, "0.0105", cb), page(m), ambiguity_threshold=0.1)
    assert (r.agreement_level, r.used_expensive_model) == ("within_threshold", False)
    assert r.consensus_table.cells[0].value == kept
    assert r.divergent_cells == [(0, 0)] and {x.value for x in r.readings} == {"0.0100", "0.0105"}
    assert 0 < r.uncertainty_score <= 0.1


def test_a_difference_above_a_raised_threshold_escalates():
    m = load()
    r = cascade(m, lines(m, "0.0100", 0.95), lines(m, "0.0120", 0.9), page(m), ambiguity_threshold=0.1)
    assert r.agreement_level == "escalated" and r.consensus_table.cells[0].value == ""


def test_equal_confidence_escalates_within_a_raised_threshold():
    m = load()
    r = cascade(m, lines(m, "0.0100"), lines(m, "0.0105"), page(m), ambiguity_threshold=0.1)
    assert r.agreement_level == "escalated" and r.consensus_table.cells[0].value == ""
    assert r.uncertainty_score == pytest.approx(0.0005 / 0.0105)


def test_calibrated_confidence_decides():
    m = load()
    flip = SimpleNamespace(calibrate_confidence=lambda c, q: {0.95: 0.8, 0.9: 0.85}[c])
    r = cascade(m, lines(m, "0.0100", 0.95), lines(m, "0.0105", 0.9), page(m),
                ambiguity_threshold=0.1, calibrator=flip)
    assert r.consensus_table.cells[0].value == "0.0105"


@pytest.mark.parametrize("x, y, kind", [("1,200", "1200", "number"), ("$ 1,200", "$1200", "currency"),
                                        ("€5", "5 €", "currency"), ("1 200", "1200", "number")])
def test_formatting_is_not_a_difference(x, y, kind):
    m = load()
    def t(v):
        cells = [c.model_copy(update={"value": v, "value_type": kind}) for c in table(m).cells]
        return page(m, table(m).model_copy(update={"cells": cells}))
    r = cascade(m, t(x), t(y), page(m))
    assert r.uncertainty_score == 0.0 and r.divergent_cells == []


def test_nothing_numeric_is_rounded():
    m = load()
    r = cascade(m, lines(m, "9007199254740993"), lines(m, "9007199254740992"), page(m))
    assert r.divergent_cells == [(0, 0)] and r.agreement_level == "escalated"


def test_opposite_signs_stay_on_the_scale():
    m = load()
    r = cascade(m, page(m, table(m, 5.0)), page(m, table(m, -5.0)), page(m))
    assert r.uncertainty_score == 1.0


def test_threshold_must_be_below_one():
    m = load()
    p = client(page(m))
    for bad in (float("inf"), float("nan"), -0.1, 1.0, 1e300):
        with pytest.raises(ValueError):
            m.ConsensusExtractor(p, p, p, bad, config=m.CascadeConfig(c_vlm=0.02))


def test_not_comparable_escalates_at_any_threshold(monkeypatch):
    m = load()
    ok = SimpleNamespace(verify=lambda t: SimpleNamespace(is_valid=True))
    monkeypatch.setitem(m.ConsensusExtractor.extract_with_cascade.__globals__,
                        "TableVerifier", lambda: ok)
    r = cascade(m, page(m, table(m)), page(m, table(m, x=0.5)), page(m),
                iou_threshold=0.0, ambiguity_threshold=0.99)
    assert r.agreement_level == "escalated" and r.uncertainty_score is None
    assert cascade(m, page(m, table(m)), page(m), page(m),
                   ambiguity_threshold=0.99).agreement_level == "escalated"


def test_the_human_sees_the_real_model_names():
    m = load()
    r = cascade(m, page(m, table(m, 5.0, by="llama-a")), page(m, table(m, 500.0, by="qwen-b")),
                page(m, table(m, 500.0, by="gpt")))
    assert {(x.model, x.extracted_by) for x in r.readings} == {
        ("a", "llama-a"), ("b", "qwen-b"), ("tiebreaker", "gpt")}


def test_errors_handed_over_are_the_candidates_own():
    m = load()
    with pytest.raises(m.HumanEscalationRequired) as e:
        pipeline_with_reflection(m, page(m, table(m, 5.0)), page(m, table(m, 500.0)), page(m))
    assert e.value.errors == m.TableVerifier().verify(e.value.table_candidate).errors != []


def test_failed_reflection_hands_over_the_candidates_own_errors():
    # The verifier here is injected: with the listing's own, the cascade has
    # already escalated every invalid table, so reflection isn't reached.
    m = load()
    strict = SimpleNamespace(verify=lambda t: SimpleNamespace(
        is_valid=False, requires_reflection=True, errors=[f"{len(t.cells)} cells"]))

    async def reflect(image, t, errors):
        return table(m, rows=4)
    ext = extractor(m, page(m, table(m)), page(m, table(m)), page(m))
    assert cascade(m, page(m, table(m)), page(m, table(m)), page(m)).agreement_level == "unanimous"
    with pytest.raises(m.HumanEscalationRequired) as e:
        asyncio.run(m.extract_with_verification(b"", 1, None, ext, strict, reflect))
    assert e.value.errors == ["2 cells"] and len(e.value.table_candidate.cells) == 2


def formatted(x, y, kind):
    m = load()

    def t(v):
        cells = [c.model_copy(update={"value": v, "value_type": kind}) for c in table(m).cells]
        return page(m, table(m).model_copy(update={"cells": cells}))
    return cascade(m, t(x), t(y), page(m))


@pytest.mark.parametrize("kind", ["number", "text"])
@pytest.mark.parametrize("x, y", [("1,5", "15"), ("1,50", "150"), ("12,34", "1234"), ("1,2345", "12345"),
                                  ("1234,567", "1234567"), ("1,200,5", "12005"), ("1,200,", "1200"),
                                  (",200", "200"), ("1.5,000", "1.5000"), ("1,50", "1.50")])
def test_a_comma_that_does_not_group_in_threes_is_a_difference(x, y, kind):
    r = formatted(x, y, kind)
    assert r.agreement_level == "escalated" and r.divergent_cells == [(0, 0), (1, 0)]


@pytest.mark.parametrize("x, y", [("1,500", "1500"), ("12,345.6", "12345.6"), ("-1,200", "-1200"),
                                  ("1,234,567", "1234567"), ("1,5", "1,5"), ("12,34", "12,34")])
def test_grouped_commas_merge_and_identical_strings_are_the_same(x, y):
    assert formatted(x, y, "number").divergent_cells == []
    assert (formatted(x, y, "text").divergent_cells == []) is (x == y)


def test_within_threshold_is_not_escalated_by_the_pipeline():
    m = load()
    a, b = lines(m, "0.0100", 0.95), lines(m, "0.0105", 0.9)
    pipe = extractor(m, a, b, page(m))
    pipe.ambiguity_threshold = 0.1

    async def reflect(image, t, errors):
        raise AssertionError("a settled, valid table needs no reflection")
    r = asyncio.run(pipe.extract_with_cascade(b"", 1, None))
    assert r.agreement_level == "within_threshold"
    out = asyncio.run(m.extract_with_verification(b"", 1, None, pipe, m.TableVerifier(), reflect))
    assert out.cells[0].value == "0.0100"


def test_a_reader_without_any_difference_still_gets_unanimous():
    m = load()
    r = cascade(m, lines(m, "0.0100"), lines(m, "0.0100"), page(m), ambiguity_threshold=0.1)
    assert r.agreement_level == "unanimous" and r.divergent_cells == []


@pytest.mark.parametrize("x, y", [("$5", "€5"), ("£1,200", "¥1200"), ("5$", "€ 5")])
def test_two_currency_signs_are_a_difference(x, y):
    r = formatted(x, y, "currency")
    assert r.agreement_level == "escalated" and r.uncertainty_score == 1.0


@pytest.mark.parametrize("kind", ["number", "currency"])
def test_a_missing_currency_sign_is_a_difference(kind):
    assert formatted("$5", "5", kind).divergent_cells == [(0, 0), (1, 0)]
    assert formatted("5", "$5", kind).divergent_cells == [(0, 0), (1, 0)]
    assert formatted("$5", "5$", kind).divergent_cells == []


@pytest.mark.parametrize("x, y", [("in come", "income"), ("AB 12", "AB12"), ("Re, d", "Red"), ("$ab", "ab"), ("1_5", "15")])
def test_text_keeps_its_words_commas_and_signs(x, y):
    for kind in ("text", "number"):
        r = formatted(x, y, kind)
        assert r.agreement_level == "escalated" and r.divergent_cells == [(0, 0), (1, 0)]


def test_text_collapses_runs_of_whitespace():
    assert formatted(" in  come\n", "in come", "text").divergent_cells == []


@pytest.mark.parametrize("x, y", [("9e999999", "-9e999999"), ("1e400", "2e400")])
def test_a_value_no_float_holds_is_not_a_number(x, y):
    try:
        r = formatted(x, y, "number")
    except Exception as error:
        pytest.fail(f"crashed: {error!r}")
    assert r.agreement_level == "escalated" and r.uncertainty_score == 1.0
    m = load()
    same = formatted("1e400", "1e400", "number").consensus_table
    assert m and all(c.numeric_value is None for c in same.cells)


def test_a_relative_difference_of_one_never_settles():
    m = load()
    r = cascade(m, lines(m, "5", 0.95), lines(m, "-500", 0.9), page(m), ambiguity_threshold=0.999)
    assert r.agreement_level == "escalated"


@pytest.mark.parametrize("sep", [",", " ", "\u00a0", "\u2009", "\u202f"])
def test_a_separator_that_groups_in_threes_merges(sep):
    for x, y in ((f"1{sep}200", "1200"), (f"1{sep}234{sep}567.5", "1234567.5"), (f"$1{sep}200", "$ 1200"),
                 (f" 1{sep}200 ", "1200"), (f"$ 1{sep}200", "1200$"), (f"-$1{sep}200", "-1200$")):
        assert formatted(x, y, "currency").divergent_cells == []


@pytest.mark.parametrize("sep", [" ", "\u00a0", "\u2009", "\u202f"])
def test_any_other_space_in_a_number_is_a_difference(sep):
    for x, y in ((f"1{sep}5", "15"), (f"12{sep}34", "1234"), (f"1{sep}2345", "12345"), (f"1{sep * 2}200", "1200")):
        assert formatted(x, y, "number").divergent_cells == [(0, 0), (1, 0)]


@pytest.mark.parametrize("x, y", [("1 234,567", "1234567"), ("1,234 567", "1234567"), ("1 234\u00a0567", "1234567"),
                                  ("1\u00a0234,567", "1 234,567"), ("5$5", "55"), ("$$5", "$5")])
def test_two_separators_in_one_number_are_a_difference(x, y):
    assert formatted(x, y, "number").divergent_cells == [(0, 0), (1, 0)]


@pytest.mark.parametrize("x", ["1 234,567", "1 5", "12,34"])
def test_the_same_string_is_the_same(x):
    assert formatted(x, x, "number").divergent_cells == []


def test_two_groups_must_both_be_threes():
    for x in ("1,234,56", "1 234 5678"):
        r = formatted(x, x.replace(",", "").replace(" ", ""), "number")
        assert r.divergent_cells == [(0, 0), (1, 0)]


def column(m, first, kind, number=None, total="10", header=False):
    """A column: `first`, 5, 5 and a total; what the gate's own verifier says of it."""
    rows = [(first, kind, number), ("5", "number", 5.0), ("5", "number", 5.0),
            (total, "number", float(total))]
    cells = [c.model_copy(update={"value": v, "value_type": k, "numeric_value": n,
                                  "is_header": header and i == 0})
             for i, (c, (v, k, n)) in enumerate(zip(table(m, rows=4).cells, rows))]
    t = table(m, rows=4).model_copy(update={"cells": cells})
    return t, m.TableVerifier().verify(t).is_valid


@pytest.mark.parametrize("kind", ["number", "currency"])
@pytest.mark.parametrize("value", ["1,5", "(1,200)", "\u22121200", "1.2M", "USD 5", "9e999999", "", "n/a"])
def test_a_number_cell_without_a_finite_value_escalates(kind, value):
    m = load()
    t, valid = column(m, value, kind)
    assert valid is False
    r = cascade(m, page(m, t), page(m, t), page(m))
    assert r.agreement_level == "escalated"


@pytest.mark.parametrize("number", [float("inf"), float("nan")])
def test_a_number_cell_with_an_infinite_value_escalates(number):
    m = load()
    assert column(m, "5", "number", number)[1] is False
    t, _ = column(m, "5", "number", number)
    assert any("not a readable number" in e for e in m.TableVerifier().verify(t).errors)


@pytest.mark.parametrize("value", ["\u20b95", "(1,200)", "\u22121200", "1,200-", "1,5", "1 5", "1_5", "1.2.3",
                                   "10%", "(1)", "€(1,200)", "12\u00a034", "+\u20b9 5"])
def test_text_that_looks_like_an_unreadable_number_escalates(value):
    m = load()
    t, valid = column(m, value, "text")
    assert valid is False
    r = cascade(m, page(m, t), page(m, t), page(m))
    assert r.agreement_level == "escalated"


@pytest.mark.parametrize("value", ["Q1 2025", "2025-11-25", "11/25", "5-10", "2025:", "1.2M", "USD 5", "n/a", "",
                                   "-", "%", "2025", "1,200", "$5", "1."])
def test_a_label_keeps_todays_behaviour(value):
    m = load()
    assert column(m, value, "text")[1] is True


def test_a_text_header_cell_keeps_todays_behaviour():
    m = load()
    assert column(m, "\u20b95", "text", header=True)[1] is True


def test_a_plain_number_is_still_summed():
    m = load()
    assert column(m, "5", "number", 5.0, total="10")[1] is False
    assert column(m, "5", "number", 5.0, total="15")[1] is True


@pytest.mark.parametrize("kind", ["number", "currency"])
@pytest.mark.parametrize("value", ["1,5", "(1,200)", "\u22121200"])
def test_a_number_header_without_a_finite_value_escalates(kind, value):
    m = load()
    t, valid = column(m, value, kind, header=True)
    assert valid is False
    assert cascade(m, page(m, t), page(m, t), page(m)).agreement_level == "escalated"


def reflected(m, corrected, weak=True):
    """An agreed, valid table; a caller's verifier that fails it once, then says what `weak` says."""
    good = table(m)

    async def reflect(image, t, errors):
        return corrected
    caller = SimpleNamespace(verify=lambda t: SimpleNamespace(
        is_valid=t is corrected and weak, requires_reflection=True, errors=["the caller's"]))
    return asyncio.run(m.extract_with_verification(
        b"", 1, None, extractor(m, page(m, good), page(m, good), page(m)), caller, reflect))


def test_a_reflected_table_the_gate_fails_goes_to_a_human():
    m = load()
    bad, valid = column(m, "5", "number", 5.0, total="10")
    assert valid is False
    with pytest.raises(m.HumanEscalationRequired) as e:
        reflected(m, bad)
    assert e.value.errors == ["the caller's"] and len(e.value.table_candidate.cells) == 2


def test_a_reflected_table_the_gate_passes_is_returned():
    m = load()
    good, valid = column(m, "5", "number", 5.0, total="15")
    assert valid is True and reflected(m, good) is good


def test_a_reflected_table_the_caller_fails_goes_to_a_human():
    m = load()
    good, _ = column(m, "5", "number", 5.0, total="15")
    with pytest.raises(m.HumanEscalationRequired):
        reflected(m, good, weak=False)


def test_no_reflected_table_goes_to_a_human():
    m = load()
    with pytest.raises(m.HumanEscalationRequired):
        reflected(m, None)
