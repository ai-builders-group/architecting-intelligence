"""The front page: its example prints what it shows, and its numbers and links are right."""

import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
README = (REPO / "README.md").read_text(encoding="utf-8")


def test_the_example_prints_what_the_front_page_shows():
    run = subprocess.run(
        [sys.executable, "examples/refund_decision.py"],
        cwd=REPO, capture_output=True, text=True, encoding="utf-8", timeout=120, check=True,
    )  # fmt: skip
    assert "```text\n" + run.stdout + "```" in README


def test_the_number_of_listings_is_right():
    pointers = (REPO / "tools/pointers.txt").read_text(encoding="utf-8").split()
    assert f"the {len(pointers)} listings" in README


def test_every_link_leads_somewhere():
    pages = ["README.md", "LISTINGS.md", "CHANGELOG.md"]
    pages += [str(p.relative_to(REPO)) for d in ("docs", "lst") for p in (REPO / d).glob("*.md")]
    for page in pages:
        text = (REPO / page).read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
            if not target.startswith("http"):
                assert ((REPO / page).parent / target).exists(), f"{page}: {target}"


def test_the_changelog_table_names_every_listing_with_an_entry():
    text = (REPO / "CHANGELOG.md").read_text(encoding="utf-8")
    table = set(re.findall(r"\d+\.\d+", text.split("## Find your listing")[1].split("\n## ")[0]))
    titles = " ".join(re.findall(r"^\*\*[^*(]*\(([\d., ]+)\)\.\*\*", text, re.M))
    bullets = " ".join(re.findall(r"^- \*\*([\d., ]+):\*\*", text, re.M))
    entries = set(re.findall(r"\d+\.\d+", titles + " " + bullets))
    assert entries == table
