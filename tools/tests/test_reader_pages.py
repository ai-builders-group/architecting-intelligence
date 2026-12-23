"""The reader's pages against the code: what a listing builds on, defines and leaves open.

tools/listing_notes.tsv is written by hand. These tests read the listings themselves, so a
page can't promise a name that isn't there or leave out a listing that is needed.
"""

import ast
import builtins
import re
import shutil
import symtable
from pathlib import Path

import get_listing
import pytest

from companion_tooling.generate import NOTE_COLUMNS, generate, load_tsv
from companion_tooling.inventory import load_inventory
from companion_tooling.reader_pages import chain, load_notes

REPO = Path(__file__).resolve().parents[2]
ROWS = {row.id: row for row in load_inventory(REPO / "tools/inventory.tsv")}
NOTES = load_notes(load_tsv(REPO / "tools/listing_notes.tsv", NOTE_COLUMNS, blank_ok=True))
WARNINGS = [
    (cells[0].split(","), cells[1])
    for cells in load_tsv(REPO / "tools/reader_notes.tsv", ["n", "ids", "note"]).values()
]
BUILTIN = {*dir(builtins), "__file__", "__name__", "__annotations__"}


def source(listing):
    return (REPO / ROWS[listing].full_path).read_text(encoding="utf-8")


def tree(listing):
    try:
        return ast.parse(source(listing))
    except SyntaxError:
        return None


PYTHON = [listing for listing in ROWS if tree(listing) is not None]


def undefined(code):
    """Names the code uses but nobody defines, by Python's own scope rules."""
    top = symtable.symtable(code, "listing", "exec")
    here = {
        s.get_name()
        for s in top.get_symbols()
        if s.is_assigned() or s.is_imported() or s.is_namespace()
    }
    out = {s.get_name() for s in top.get_symbols() if s.is_referenced()}
    tables = list(top.get_children())
    while tables:
        table = tables.pop()
        out |= {s.get_name() for s in table.get_symbols() if s.is_referenced() and s.is_global()}
        tables += table.get_children()
    return out - here - BUILTIN


def said(listing):
    """What the page names as the reader's part, also through the pages it points to."""
    notes = NOTES[listing]
    text = notes.you_add + notes.shows
    for item in re.findall(r"\[(lst-\d+\.\d+)\]", text):
        text += NOTES[item].you_add
    return " ".join(re.findall(r"`([^`]+)`", text))


def test_the_notes_cover_every_listing():
    assert set(NOTES) == set(ROWS)
    assert {item for ids, _ in WARNINGS for item in ids} <= set(ROWS)


@pytest.mark.parametrize("listing", PYTHON)
def test_the_named_code_is_in_the_file(listing):
    body = tree(listing).body
    kinds = ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef
    here = {n.name for n in body if isinstance(n, kinds)}
    assert set(NOTES[listing].names) <= here


@pytest.mark.parametrize("listing", [item for item in PYTHON if NOTES[item].names])
def test_nothing_is_missing_that_the_page_does_not_say(listing):
    code, _ = get_listing.joined(listing)
    text = said(listing)
    assert [n for n in sorted(undefined(code)) if not re.search(rf"\b{n}\b", text)] == []


@pytest.mark.parametrize("listing", PYTHON)
def test_what_silently_does_nothing_is_on_the_page(listing):
    """An empty function gives no error, so only the page can tell the reader about it."""
    for owner in ast.walk(tree(listing)):
        if not isinstance(owner, ast.ClassDef | ast.Module):
            continue
        bases = [ast.unparse(b) for b in getattr(owner, "bases", [])]
        if any("Protocol" in b or "ABC" in b for b in bases):
            continue  # says only what your own class must offer
        for n in owner.body:
            if not isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef):
                continue
            last = n.body[-1]
            empty = isinstance(last, ast.Pass) or (
                isinstance(last, ast.Expr) and isinstance(last.value, ast.Constant)
            )
            if empty and not any("abstract" in ast.unparse(d) for d in n.decorator_list):
                assert re.search(rf"\b{n.name}\b", said(listing)), n.name


@pytest.mark.parametrize("listing", PYTHON)
def test_a_made_up_address_is_on_the_page(listing):
    """It works without an error, so a mail or a request can go out with it."""
    code = tree(listing)
    texts = {
        id(n.value)
        for n in ast.walk(code)
        if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
    }
    made_up = [
        n.value
        for n in ast.walk(code)
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in texts
        if re.search(r"https?://[\w.-]*example\.(com|org|net)", n.value)
    ]
    assert not made_up or "made up" in NOTES[listing].you_add, made_up


@pytest.mark.parametrize("listing", PYTHON)
def test_what_raises_until_written_is_on_the_page(listing):
    """A method that only raises NotImplementedError has to be named, on the page or as known."""
    text = NOTES[listing].you_add + " ".join(t for ids, t in WARNINGS if listing in ids)
    for owner in ast.walk(tree(listing)):
        if not isinstance(owner, ast.ClassDef | ast.Module):
            continue
        for n in owner.body:
            if not isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef):
                continue
            last = n.body[-1]
            raises = isinstance(last, ast.Raise) and last.exc is not None
            if raises and "NotImplementedError" in ast.unparse(last):
                assert n.name in text, n.name


def test_the_pages_are_what_the_generator_writes(tmp_path):
    copy = tmp_path / "repo"
    shutil.copytree(REPO, copy, ignore=shutil.ignore_patterns(".git", "lst", ".test-work", "build"))
    tools = copy / "tools"
    generate(
        tools / "inventory.tsv", copy, tools / "listings_meta.tsv", tools / "chapters.tsv",
        tools / "known_issues.tsv", tools / "listing_notes.tsv", tools / "reader_notes.tsv",
    )  # fmt: skip
    for name in ["LISTINGS.md", "docs/KNOWN_ISSUES.md", *(f"lst/{item}.md" for item in ROWS)]:
        written = (copy / name).read_text(encoding="utf-8")
        assert written == (REPO / name).read_text(encoding="utf-8")


def test_a_known_problem_stands_before_the_instructions():
    for ids, text in WARNINGS:
        for item in ids:
            page = (REPO / f"lst/{item}.md").read_text(encoding="utf-8")
            assert page.index(text) < page.index("## Use it")


def test_at_most_three_known_problems_stand_on_a_page():
    """With more, nobody reads the first one."""
    for listing in ROWS:
        assert sum(listing in ids for ids, _ in WARNINGS) <= 3, listing


def test_smaller_points_stand_at_the_bottom():
    for listing in ROWS:
        page = (REPO / f"lst/{listing}.md").read_text(encoding="utf-8")
        above, _, below = page.partition("\n## Also good to know\n")
        assert bool(below) == bool(NOTES[listing].more), listing
        assert "- **File:**" in above and "\n## " not in below, listing


def test_the_label_table_names_exactly_the_labels_of_the_file():
    code = source("lst-13.1")
    page = (REPO / "lst/lst-13.1.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| (H\d+) \| (.+) \|$", page, re.M)
    assert [label for label, _ in rows] == sorted(
        set(re.findall(r"\bH\d+\b", code)), key=lambda label: int(label[1:])
    )
    for label, text in rows:
        for name in re.findall(r"\w+", " ".join(re.findall(r"`([^`]+)`", text))):
            assert re.search(rf"\b{name}\b", code), f"{label}: {name}"


def test_only_files_that_run_alone_get_a_command():
    for listing, row in ROWS.items():
        page = (REPO / f"lst/{listing}.md").read_text(encoding="utf-8")
        assert ("`python chapters/" in page) == (row.classification == "runs")
