"""Listing pages for readers: known problems first, then how to use the file.

The facts come from tools/listing_notes.tsv (one row per listing), tools/reader_notes.tsv
(known problems) and docs/SERVICES.md. tests/test_reader_pages.py checks them against the code.
"""

import ast
import re
from collections.abc import Callable
from pathlib import Path
from typing import NamedTuple

from companion_tooling.inventory import Listing, local_path

FUTURE = "from __future__ import annotations"


class Notes(NamedTuple):
    builds_on: list[str]
    names: list[str]
    you_add: str
    shows: str


def split_cell(cell: str) -> list[str]:
    return [part.strip() for part in cell.split(",") if part.strip()]


def load_notes(table: dict[str, list[str]]) -> dict[str, Notes]:
    return {
        key: Notes(split_cell(cells[0]), split_cell(cells[1]), cells[2].strip(), cells[3].strip())
        for key, cells in table.items()
    }


def chain(notes: dict[str, Notes], listing: str, seen: tuple[str, ...] = ()) -> list[str]:
    """Every earlier listing this one builds on, in the order in which their code must stand."""
    if listing in seen:
        raise ValueError(f"{listing} builds on itself")
    out: list[str] = []
    for earlier in notes[listing].builds_on:
        for item in [*chain(notes, earlier, (*seen, listing)), earlier]:
            if item not in out:
                out.append(item)
    return out


def services(repo: Path) -> dict[str, list[str]]:
    """Listing -> services, read from the table in docs/SERVICES.md."""
    out: dict[str, list[str]] = {}
    path = repo / "docs/SERVICES.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        for listing in re.findall(r"lst-\d+\.\d+", cells[-1]) if len(cells) == 3 else []:
            out.setdefault(listing, []).append(cells[0])
    return out


def changed(repo: Path) -> set[str]:
    """Listings with an entry in the changelog: "**Title (1.2, 1.3).**" or "- **1.2, 1.3:**"."""
    path = repo / "CHANGELOG.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    titles = re.findall(r"^\*\*[^*(]*\(([\d., ]+)\)\.?\*\*", text, re.M)
    titles += re.findall(r"^- \*\*([\d., ]+):\*\*", text, re.M)
    return {f"lst-{number}" for title in titles for number in re.findall(r"\d+\.\d+", title)}


def words(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def links(ids: list[str]) -> str:
    return words([f"[{item}]({item}.md)" for item in ids])


def is_python(path: Path) -> bool:
    try:
        ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:
        return False
    return True


def on_its_own(row: Listing, notes: Notes, earlier: list[str], needs: list[str]) -> str:
    if row.classification == "runs":
        return f"Yes. {notes.shows}" if notes.shows else (
            "Yes, but it prints nothing: it defines code to import."
        )
    if notes.shows:
        return notes.shows
    if row.classification == "sketch":
        source = f" It takes names from {links(earlier)}." if earlier else ""
        return f"No. It's a sketch to read: parts are missing.{source}"
    if earlier:
        order = " above it, in this order," if len(earlier) > 1 else " above it"
        return f"No. Put the code of {links(earlier)}{order} in one file."
    return "It defines code to import and prints nothing. The code works only with " + (
        f"{words(needs)}." if needs else "the service below."
    )


def install_line(row: Listing, packs: list[str], sets: dict[str, set[str]]) -> str:
    if not packs:
        return "Python 3.12 or newer. No packages."
    cover = [name for name, have in sets.items() if {p.lower() for p in packs} <= have]
    listed = words([f"`{p}`" for p in packs])
    if not cover:
        return f"Python 3.12 or newer, {listed}."
    best = min(cover, key=lambda name: (len(sets[name]), name))
    return f"Python 3.12 or newer, then `pip install -r requirements/{best}` (it needs {listed})."


def page(
    row: Listing,
    title: str,
    what: str,
    notes: Notes,
    earlier: list[str],
    needs: list[str],
    packs: list[str],
    sets: dict[str, set[str]],
    warnings: list[str],
    in_changelog: bool,
    python: bool,
    future: bool,
) -> str:
    lines = [f"# {title} ({row.id})", "", what, ""]
    if warnings:
        lines += ["## Known problems", "", *(f"- {text}" for text in warnings), ""]
    lines += ["## Use it", "", f"- **On its own:** {on_its_own(row, notes, earlier, needs)}"]
    runs = row.classification == "runs"
    if python and (runs or notes.names):
        lines.append(f"- **Install:** {install_line(row, packs, sets)}")
    if needs:
        lines.append(f"- **Service:** {words(needs)} ([setup notes](../docs/SERVICES.md)).")
    if notes.you_add:
        lines.append(f"- **You add:** {notes.you_add}")
    if runs:
        label = "Run" if notes.shows else "Check that it loads"
        lines.append(f"- **{label}:** `python {row.full_path}`")
    if notes.names and python and row.classification != "sketch":
        module = row.id.replace("-", "_").replace(".", "_")
        first = f" Keep `{FUTURE}` as its first line." if future else ""
        lines.append(
            f"- **Import it:** save the code in your project as `{module}.py`, then "
            f"`from {module} import {', '.join(notes.names)}`.{first}"
        )
    if in_changelog:
        lines.append(
            "- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed "
            "and what to do."
        )
    chapter = int(row.chapter)
    lines.append(f"- **File:** [{row.full_path}](../{row.full_path}) (chapter {chapter})")
    return "\n".join(lines) + "\n"


def index_note(row: Listing, notes: Notes, needs: list[str], warned: bool) -> str:
    parts = ["**known problem**"] if warned else []
    if notes.builds_on:
        parts.append("builds on " + words([item[4:] for item in notes.builds_on]))
    if row.classification == "sketch":
        parts.append("to read, not to run")
    if needs:
        parts.append("needs " + words(needs))
    text = "; ".join(parts)
    return text[:1].upper() + text[1:] if not warned else "**Known problem**" + text[17:]


def build_reader_pages(
    rows: list[Listing],
    repo: Path,
    info: dict[str, list[str]],
    notes: dict[str, Notes],
    warnings: list[tuple[list[str], str]],
    sets: dict[str, set[str]],
    packages: Callable[[Path], list[str]],
) -> dict[str, str]:
    """Path -> text for every listing page, LISTINGS.md and docs/KNOWN_ISSUES.md."""
    ids = {row.id for row in rows}
    if set(notes) != ids or set(info) != ids:
        raise ValueError("listing notes do not cover the inventory exactly")
    if {item for group, _ in warnings for item in group} - ids:
        raise ValueError("known problem for an id not in the inventory")
    by_id = {row.id: local_path(repo, row.full_path) for row in rows}
    service_of, log = services(repo), changed(repo)
    outputs: dict[str, str] = {}
    table = [
        "# Listings",
        "",
        "Search for the number from the book, for example `lst-6.18`. The number opens its page, "
        "the path opens the code.",
        "",
        "| Chapter | Listing | What it is | File | Before you use it |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        title, what = info[row.id]
        earlier = chain(notes, row.id)
        files = [by_id[item] for item in [*earlier, row.id]]
        needs: list[str] = []
        for item in [*earlier, row.id]:
            needs += [service for service in service_of.get(item, []) if service not in needs]
        packs = sorted({name for path in files for name in packages(path)})
        mine = [text for group, text in warnings if row.id in group]
        future = bool(earlier) and any(
            FUTURE in path.read_text(encoding="utf-8") for path in files
        )
        outputs[f"lst/{row.id}.md"] = page(
            row, title, what, notes[row.id], earlier, needs, packs, sets, mine,
            row.id in log, is_python(by_id[row.id]), future,
        )
        table.append(
            f"| {int(row.chapter)} | [{row.id}](lst/{row.id}.md) | {title} "
            f"| [{row.full_path}]({row.full_path}) "
            f"| {index_note(row, notes[row.id], service_of.get(row.id, []), bool(mine))} |"
        )
    outputs["LISTINGS.md"] = "\n".join(table) + "\n"
    outputs["docs/KNOWN_ISSUES.md"] = "\n".join([
        "# Known problems",
        "",
        "Each of these also stands on the page of the listing it concerns. Mistakes that are "
        "already corrected, and what to do if you copied one: [CHANGELOG.md](../CHANGELOG.md).",
        "",
        *(f"- {text}" for _, text in warnings),
    ]) + "\n"
    return outputs
