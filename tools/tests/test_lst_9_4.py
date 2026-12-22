"""Cross-footing on labelled tables, absence branches and the row-shift limit (lst-9.2 to 9.4).

Some tests fail on the earlier listings. The others hold current behaviour, including
the silent loss of an unmatched row: the listing does not count rows, and the chapter
proposes that check separately. COMPANION_CH09_DIR points the tests at another
chapters/ch09 directory.
"""
import asyncio
import os
from pathlib import Path

import pytest

pytest.importorskip("scipy")
pytest.importorskip("pydantic")
CH = Path(os.environ.get("COMPANION_CH09_DIR") or Path(__file__).resolve().parents[2] / "chapters/ch09")


def load():
    m: dict = {"__name__": "ch09"}
    for name in ("9.2", "9.3", "9.4"):
        path = CH / f"lst-{name}.py"
        exec(compile(path.read_text(encoding="utf-8"), str(path), "exec", dont_inherit=True), m)
    return type("M", (), m)


M = load()


def grid(rows, header=True):
    """Row 0 is the heading when header=True; ints are numbers, None is an unread number cell."""
    cells = []
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            text = isinstance(v, str)
            cells.append(M.TableCell(
                row_index=r, col_index=c, value="" if v is None else str(v),
                value_type="text" if text else "number",
                is_header=header and r == 0 and text,
                numeric_value=None if text or v is None else v, confidence=0.99,
                bbox=M.BoundingBox(x1=c / 10, x2=(c + 1) / 10, y1=r / 10, y2=(r + 1) / 10)))
    return M.StructuredTable(
        table_id="x", page_number=1, cells=cells, num_rows=len(rows), num_cols=len(rows[0]),
        table_bbox=M.BoundingBox(x1=0, x2=1, y1=0, y2=1), table_type="financial",
        has_totals_row=True, extracted_by="fixture")


def page(*tables, conf=0.95):
    return M.PageExtraction(page_number=1, content_type="table", tables=list(tables),
                            extraction_confidence=conf, extracted_by="t")


def cascade(a, b, c=None):
    async def call(p):
        async def f(image, n):
            return p.model_copy(deep=True)
        return f

    async def run():
        ex = M.ConsensusExtractor(await call(a), await call(b), await call(c or a),
                                  config=M.CascadeConfig(c_vlm=0.01965))
        return await ex.extract_with_cascade(b"", 1, None)
    return asyncio.run(run())


def verify(t):
    return M.TableVerifier().verify(t)


LABELLED = [["Item", "East", "West"], ["A", 10, 20], ["B", 5, 5], ["Total", 15, 25]]


# Fail on the earlier listings
def test_labelled_total_row_passes():
    r = verify(grid(LABELLED))
    assert r.is_valid, r.errors


def test_labelled_table_without_total_keyword_uses_last_row_and_passes():
    r = verify(grid(LABELLED[:3] + [["Sum", 15, 25]]))
    assert r.is_valid, r.errors


def test_totals_column_found_by_its_heading_checks_row_sums():
    t = grid([["Item", "East", "West", "Total"], ["A", 10, 20, 30], ["B", 5, 5, 10],
              ["Total", 15, 25, 40]])
    r = verify(t)
    assert r.is_valid, r.errors


def test_agreeing_labelled_reads_skip_the_tiebreaker():
    res = cascade(page(grid(LABELLED)), page(grid(LABELLED)))
    assert (res.agreement_level, res.used_expensive_model) == ("unanimous", False)
    assert res.cost_usd == pytest.approx(0.002)


# Every rejection is kept
def test_wrong_column_total_in_labelled_table_fails():
    r = verify(grid(LABELLED[:3] + [["Total", 16, 25]]))
    assert not r.is_valid and any("Column 1" in e for e in r.errors)


def test_wrong_row_total_in_totals_column_fails():
    t = grid([["Item", "East", "West", "Total"], ["A", 10, 20, 31], ["B", 5, 5, 10],
              ["Total", 15, 25, 41]])
    r = verify(t)
    assert not r.is_valid and any("Row 1" in e for e in r.errors)


def test_unread_total_cell_fails():
    r = verify(grid(LABELLED[:3] + [["Total", None, 25]]))
    assert not r.is_valid


def test_numbers_typed_as_text_are_not_a_label_column():
    """No blind column skipping: a text column of digits is still summed, and fails."""
    t = grid([["Item", "East"], ["A", 10], ["B", 5], ["Total", 15]])
    for cell in t.cells:
        if cell.col_index == 1 and cell.row_index > 0:
            cell.value_type, cell.numeric_value = "text", None
    assert not verify(t).is_valid


def test_unreadable_number_in_label_position_is_still_an_error():
    t = grid([["Item", "East"], ["A", 10], ["1,2.3.4", 5], ["Total", 15]])
    r = verify(t)
    assert not r.is_valid and any("not a readable number" in e for e in r.errors)


def test_numeric_only_table_passes():
    assert verify(grid([r[1:] for r in LABELLED])).is_valid


# Absence branches of lst-9.3
@pytest.mark.parametrize("conf,expensive", [(0.69, True), (0.70, False)])
def test_neither_reads_a_table_confidence_alone_decides(conf, expensive):
    res = cascade(page(conf=conf), page(conf=conf))
    assert res.used_expensive_model is expensive


def test_one_sided_absence_goes_to_the_tiebreaker():
    res = cascade(page(grid(LABELLED[1:], header=False)), page())
    assert res.used_expensive_model is True


# Row shift: current behaviour, the gap the chapter's row-count rule proposes to close
def test_no_total_keyword_selects_the_last_row():
    t = grid([[10, 20], [5, 5], [15, 25]], header=False)
    assert M.TableVerifier()._detect_totals_row(t) == 2


def _drop_row(a_rows, missing):
    a = grid(a_rows, header=False)
    b = grid([r for i, r in enumerate(a_rows) if i != missing], header=False)
    for cell in b.cells:  # B's boxes sit where A saw the same row
        src = cell.row_index + (1 if cell.row_index >= missing else 0)
        cell.bbox = a.get_cell(src, cell.col_index).bbox
    return a, b


def test_missing_zero_row_is_accepted_unanimously_without_a_flag():
    a, b = _drop_row([[10, 20], [0, 0], [5, 5], [15, 25]], 1)
    res = cascade(page(a), page(b))
    assert (res.agreement_level, res.used_expensive_model) == ("unanimous", False)
    assert res.divergent_cells == [] and len(res.consensus_table.cells) == 6
    assert verify(res.consensus_table).is_valid


def test_missing_subtotal_row_passes_by_accident():
    """The full reading fails its sum (the subtotal is counted twice); the lossy one passes."""
    rows = [[10, 20], [5, 5], [15, 25], [15, 25]]
    assert not verify(grid(rows, header=False)).is_valid
    a, b = _drop_row(rows, 2)
    res = cascade(page(a), page(b))
    assert len(res.consensus_table.cells) == 6
    assert verify(res.consensus_table).is_valid


# Tables of placeholders: also fail on the earlier listings
PLACEHOLDER_ONLY = [["Item", "East"], ["A", "N/A"], ["B", "—"], ["Total", "N/A"]]
PLACEHOLDER_COLUMN = [["Item", "East", "West"], ["A", 10, "N/A"], ["B", 5, "—"],
                      ["Total", 15, "N/A"]]


def test_placeholder_only_table_is_not_valid():
    """No column holds a number, so no sum is checked: never valid."""
    r = verify(grid(PLACEHOLDER_ONLY))
    assert not r.is_valid
    assert any("No row or column sum was checked" in e for e in r.errors), r.errors


def test_placeholder_only_table_is_not_unanimous():
    x = page(grid(PLACEHOLDER_ONLY))
    out = cascade(x, x)
    assert out.agreement_level != "unanimous"
    assert out.used_expensive_model


def test_placeholder_column_is_checked_not_skipped():
    """A column of N/A and dashes is a value column with missing values, not row labels."""
    t = grid(PLACEHOLDER_COLUMN)
    assert M.TableVerifier._label_columns(t) == {0}
    r = verify(t)
    assert not r.is_valid
    assert any("Column 2 has no readable total" in e for e in r.errors), r.errors


def test_placeholder_column_escalates():
    x = page(grid(PLACEHOLDER_COLUMN))
    assert cascade(x, x).agreement_level != "unanimous"


# Controls: pass on the earlier listings too
def test_label_column_with_a_dash_label_stays_a_label_column():
    rows = [["Item", "East", "West"], ["A", 10, 20], ["—", 5, 5], ["Total", 15, 25]]
    assert M.TableVerifier._label_columns(grid(rows)) == {0}
    assert verify(grid(rows)).is_valid


def test_good_labelled_table_checks_both_columns():
    r = verify(grid(LABELLED))
    assert r.is_valid and not r.errors


def test_bad_labelled_total_still_fails():
    r = verify(grid(LABELLED[:3] + [["Total", 16, 25]]))
    assert not r.is_valid
    assert any("Column 1 sum mismatch" in e for e in r.errors), r.errors
