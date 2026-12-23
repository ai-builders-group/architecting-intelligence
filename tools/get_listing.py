"""Write a listing, with every earlier listing it builds on, into one file you can import.

From the repository's top folder:

    python tools/get_listing.py lst-5.12               writes lst_5_12.py here
    python tools/get_listing.py lst-5.12 --to ../app   writes it into another folder

It never overwrites a file. The code stays as it is; only `from __future__ import annotations`
moves to the first line, because Python allows it nowhere else.
"""

import argparse
import re
import sys
from pathlib import Path

from companion_tooling.generate import NOTE_COLUMNS, load_tsv
from companion_tooling.inventory import load_inventory, local_path
from companion_tooling.reader_pages import FUTURE, chain, is_python, load_notes, module_name

REPO = Path(__file__).resolve().parents[1]


def joined(listing: str, repo: Path = REPO) -> tuple[str, list[str]]:
    """The code of a listing and of all it builds on, and the ids in their order."""
    rows = {row.id: row for row in load_inventory(repo / "tools/inventory.tsv")}
    notes = load_notes(load_tsv(repo / "tools/listing_notes.tsv", NOTE_COLUMNS, blank_ok=True))
    if listing not in rows:
        raise ValueError(f"{listing} has no file here. Search LISTINGS.md, or see the book.")
    path = local_path(repo, rows[listing].full_path)
    if not is_python(path) or not notes[listing].names:
        raise ValueError(f"{listing} is no code to import. Its page: lst/{listing}.md")
    ids = [*chain(notes, listing), listing]
    parts, future = [], False
    for item in ids:
        lines = local_path(repo, rows[item].full_path).read_text(encoding="utf-8").splitlines()
        future = future or FUTURE in lines
        parts.append("\n".join([f"# {item}", *(line for line in lines if line != FUTURE)]))
    return (FUTURE + "\n\n" if future else "") + "\n\n\n".join(parts) + "\n", ids


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("listing", help="for example lst-5.12")
    parser.add_argument("--to", type=Path, default=Path("."), help="folder to write into")
    args = parser.parse_args(argv)
    listing = "lst-" + args.listing.removeprefix("lst-").replace("-", ".")
    try:
        code, ids = joined(listing)
        target = args.to / f"{module_name(listing)}.py"
        with target.open("x", encoding="utf-8") as file:
            file.write(code)
    except FileExistsError:
        print(f"{target} is already there. Move it away first.", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Wrote {target} from {', '.join(ids)}.")
    print(f"What it needs and what you add: lst/{listing}.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
