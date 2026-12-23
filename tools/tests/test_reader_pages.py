"""The reader's pages against the code: what a listing builds on, defines and leaves open.

tools/listing_notes.tsv is written by hand. These tests read the listings themselves, so a
page can't promise a name that isn't there or leave out a listing that is needed.
"""

import ast
import builtins
import re
import shutil
from pathlib import Path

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
BUILTIN = {*dir(builtins), "__file__", "__name__"}


def source(listing):
    return (REPO / ROWS[listing].full_path).read_text(encoding="utf-8")


def tree(listing):
    try:
        return ast.parse(source(listing))
    except SyntaxError:
        return None


PYTHON = [listing for listing in ROWS if tree(listing) is not None]


def bound(module):
    """Every name the module binds in any scope."""
    out = set()
    for n in ast.walk(module):
        if isinstance(n, ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            out.add(n.name)
        elif isinstance(n, ast.Import | ast.ImportFrom):
            out |= {(a.asname or a.name).split(".")[0] for a in n.names}
        elif isinstance(n, ast.arg):
            out.add(n.arg)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            out.add(n.name)
        elif isinstance(n, ast.Name) and not isinstance(n.ctx, ast.Load):
            out.add(n.id)
    return out


def used(module):
    return {n.id for n in ast.walk(module) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}


def test_the_notes_cover_every_listing():
    assert set(NOTES) == set(ROWS)
    assert {item for ids, _ in WARNINGS for item in ids} <= set(ROWS)


@pytest.mark.parametrize("listing", PYTHON)
def test_the_named_code_is_in_the_file(listing):
    body = tree(listing).body
    here = {n.name for n in body if isinstance(n, ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef)}
    assert set(NOTES[listing].names) <= here


@pytest.mark.parametrize("listing", PYTHON)
def test_nothing_is_missing_that_the_page_does_not_say(listing):
    files = [tree(item) for item in [*chain(NOTES, listing), listing]]
    missing = used(files[-1]) - set().union(*(bound(f) for f in files)) - BUILTIN
    said = set(re.findall(r"`(\w+)", NOTES[listing].you_add + NOTES[listing].shows))
    if ROWS[listing].full_path.endswith("lst-18.2.txt"):
        return  # JSON that happens to parse as Python
    linked = re.findall(r"lst-\d+\.\d+", NOTES[listing].you_add)
    for item in linked:
        said |= bound(tree(item)) if tree(item) else set()
    assert missing <= said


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
            if isinstance(last, ast.Raise) and last.exc and "NotImplementedError" in ast.unparse(last):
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
        assert (copy / name).read_text(encoding="utf-8") == (REPO / name).read_text(encoding="utf-8")


def test_a_known_problem_stands_before_the_instructions():
    for ids, text in WARNINGS:
        for item in ids:
            page = (REPO / f"lst/{item}.md").read_text(encoding="utf-8")
            assert page.index(text) < page.index("## Use it")


def test_only_files_that_run_alone_get_a_command():
    for listing, row in ROWS.items():
        page = (REPO / f"lst/{listing}.md").read_text(encoding="utf-8")
        assert ("`python chapters/" in page) == (row.classification == "runs")
