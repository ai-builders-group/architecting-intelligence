"""The front page: its example prints what it shows, and its numbers and links are right."""

import re
import runpy
import subprocess
import sys
from pathlib import Path

from companion_tooling.reader_pages import changed

REPO = Path(__file__).resolve().parents[2]
README = (REPO / "README.md").read_text(encoding="utf-8")


def test_the_example_prints_what_the_front_page_shows():
    run = subprocess.run(
        [sys.executable, "examples/refund_decision.py"],
        cwd=REPO, capture_output=True, text=True, encoding="utf-8", timeout=120, check=True,
    )  # fmt: skip
    assert "```text\n" + run.stdout + "```" in README


def test_the_same_refund_goes_out_once_and_is_stopped_once():
    """The promise of the example. Both going out, or both being stopped, breaks it."""
    listing = runpy.run_path(str(REPO / "chapters/ch01/lst-1.11.py"))
    agent = listing["L3Agent"](whitelist=["issue_refund"])
    results = [
        agent.process_refund("ABCD1234", 40.0, "Duplicate charge", refundable_remaining=left)
        for left in (100.0, 25.0)
    ]
    assert [r.safe for r in results] == [True, False]
    assert results[0].confidence_score == results[1].confidence_score
    assert [v.rule for v in results[1].violations] == ["refundable_remaining"]


def test_the_number_of_listings_is_right():
    pointers = (REPO / "tools/pointers.txt").read_text(encoding="utf-8").split()
    assert f"the {len(pointers)} listings" in README


def anchors(path):
    text = path.read_text(encoding="utf-8")
    heads = re.findall(r"^#+ (.+)$", text, re.M)
    slugs = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in heads}
    return slugs | set(re.findall(r'<a id="([^"]+)"', text))


def test_every_link_leads_somewhere():
    pages = ["README.md", "BROWSE.md", "LISTINGS.md", "CHANGELOG.md"]
    pages += [str(p.relative_to(REPO)) for d in ("docs", "lst") for p in (REPO / d).glob("*.md")]
    for page in pages:
        text = (REPO / page).read_text(encoding="utf-8")
        for target, anchor in re.findall(r"\]\(([^)#\s]*)(?:#([^)\s]+))?\)", text):
            if not target.startswith("http"):
                file = (REPO / page).parent / target if target else REPO / page
                assert file.exists(), f"{page}: {target}"
                assert not anchor or anchor in anchors(file), f"{page}: {target}#{anchor}"


def test_the_day_and_the_test_numbers_are_set():
    """...-NOT-SET stands where nobody knows the fact yet. It must never be published."""
    pages = [REPO / "CHANGELOG.md", REPO / "README.md", *(REPO / "lst").glob("*.md")]
    assert [p.name for p in pages if "-NOT-SET" in p.read_text(encoding="utf-8")] == []


def test_the_front_page_is_right_about_exceptions():
    rows = (REPO / "tools/known_issues.tsv").read_text(encoding="utf-8").splitlines()[1:]
    assert ("that list is empty" in README) == (not any(row.strip() for row in rows))


def test_the_services_page_counts_right():
    text = (REPO / "docs/SERVICES.md").read_text(encoding="utf-8")
    rows = [line.strip("|").split("|") for line in text.splitlines() if "lst-" in line]
    ids = [re.findall(r"lst-\d+\.\d+", row[-1]) for row in rows]
    assert [int(row[1]) for row in rows] == [len(group) for group in ids]
    assert f"{len({item for group in ids for item in group})} listings expect" in text


def test_the_changelog_table_leads_from_every_number_to_its_entries():
    text = (REPO / "CHANGELOG.md").read_text(encoding="utf-8")
    table = text.split("## Find your listing")[1].split("\n## ")[0]
    there = {(f"lst-{n}", a) for n, a in re.findall(r"\[(\d+\.\d+)\]\(#([\w-]+)\)", table)}
    entries = {(item, a) for item, found in changed(REPO).items() for _, a in found}
    assert there == entries
    plain = re.sub(r'<a id="[^"]+"></a>', "", text)
    starts = re.findall(
        r"^\*\*[^*(]*\([^)]*\d\.\d[^)]*\)\.\*\*|^- \*\*[\d., ]+:\*\*", plain, re.M
    )
    assert len(starts) == len({a for _, a in entries})  # no entry without an anchor
