# Maintaining the companion code

## What is checked

The pointer check confirms that all 148 pointers resolve to a file and a landing page. Every Python file in `chapters/` compiles with Python 3.12. The listing pages are generated from the lists in `tools/`.

Before release, the files were also checked for syntax, and every excerpt shown in the book was checked against its full listing: the excerpt's code lines appear in the file, in order.

These checks confirm that the files are present and well formed. They do not exercise the code against live services. CI runs L0 without excerpt inputs; the pre-release excerpt check is separate.

## Executing standalone listings

The `run-listings` CI job uses Python 3.12, installs `requirements/all.txt` (with
CPU-only PyTorch), and executes every row with `class` equal to `runs` in
`tools/inventory.tsv`, including Python code stored in `.txt` files. Listings execute as separate Python processes from the repository root, with a
60-second timeout and no live services required.

Run `python tools/run_listings.py` locally after installing the same dependencies.
Use `--only lst-1.3 lst-1.8`, `--timeout 30`, or `--report build/custom.json` to
select IDs, change the per-listing timeout, or choose the report path. Relative
report paths resolve from the repository root. The default JSON report is
`build/run_listings.json`; it records pass/fail, exit codes, timeouts, the last
20 stderr lines, and known-issue verdicts. A summary table is also printed.

`tools/known_issues.tsv` has tab-separated `id` and `note` columns. A failing
listing in that file is reported but does not fail the job; an unlisted failure
or a listed listing that now passes fails the job. Remove stale entries after
confirming the fix. Only executed `runs` rows are checked for stale entries,
including when `--only` selects a subset. Do not exempt new failures without
investigating them.

## Files and generated pages

`tools/companion_tooling/` holds the offline tooling, and `tools/tests/` holds its tests and fixtures. `tools/inventory.tsv` records listing paths and classes. `tools/pointers.txt` records the book's pointers. `tools/listings_meta.tsv` supplies the titles and descriptions for listing pages and the index.

Two lists hold what a reader has to know before using a listing:

- `tools/listing_notes.tsv` has one row per listing: `builds_on` (the earlier listings whose code it needs directly; the generator works out the whole chain), `names` (what to import), `you_add` (what the reader has to supply, stubs included; ` // ` separates several points), `shows` (what it prints, only if it prints something) `also_install` (packages that no requirements file has) and `more` (smaller points for the bottom of the page, separated like those in `you_add`). `tools/tests/test_reader_pages.py` compares these rows with the code.
- `tools/reader_notes.tsv` holds the known problems (`n`, `ids`, `note`). Each note appears at the top of the page of every listing in `ids`, and all of them in `docs/KNOWN_ISSUES.md`, by chapter and otherwise in the order of the list. Only what can cost money, data or access without an error belongs here, the worst first and at most three for each listing; everything else goes into `more`. Delete a row once the problem is corrected, and add an entry to `CHANGELOG.md`.

Somebody new must never need the changelog. If a "Do" there also holds for a person who has never copied anything, it belongs in `you_add`, above all where the code gives no error without it.

When you add an entry to `CHANGELOG.md`, give it an anchor in the form of the others and add its numbers to the table there. If a mistake also reaches listings whose own files didn't change, name them in the title: `(10.4; also affects 10.5)`. While the day of publication is open, write `DATE-NOT-SET` in its place, and `TESTS-NOT-SET` for test numbers of that version; `tools/tests/test_front_page.py` fails until both are replaced. The pages link to the entries by themselves.

`tools/get_listing.py` writes a listing with everything it builds on into one file. It uses `builds_on` and changes nothing in the code except the place of `from __future__ import annotations`.

`tools/chapters.tsv` holds blank titles until chapter titles are public. Use chapter numbers in public text for now.

From the repository root, regenerate the listing pages, `LISTINGS.md` and `docs/KNOWN_ISSUES.md` with:

```sh
PYTHONPATH=tools python -m companion_tooling generate --inventory tools/inventory.tsv --repo . --meta tools/listings_meta.tsv --chapters tools/chapters.tsv --issues tools/known_issues.tsv --notes tools/listing_notes.tsv --warnings tools/reader_notes.tsv
```

Don't edit the generated pages by hand. `README.md`, `BROWSE.md`, `CHANGELOG.md` and `docs/SERVICES.md` are written by hand. `tools/known_issues.tsv` is something else than `tools/reader_notes.tsv`: it exempts a listing that fails in CI (see above).

The `# --8<--` comment lines in listing files are excerpt markers used by the excerpt check. They are harmless Python comments and are kept on purpose.

## Local checks

Use Python 3.12. These steps mirror `.github/workflows/ci.yml`; run them from the repository root:

```sh
python -m pip install ruff==0.17.3 mypy==1.19.0
export COMPANION_ROOT='.'
export PYTHONPATH=tools
python -m companion_tooling l0 --inventory "$COMPANION_ROOT/tools/inventory.tsv" --repo "$COMPANION_ROOT"
python -m companion_tooling check_pointers --inventory "$COMPANION_ROOT/tools/inventory.tsv" --pointers "$COMPANION_ROOT/tools/pointers.txt" --repo "$COMPANION_ROOT"
(cd tools && ruff check companion_tooling && mypy companion_tooling)
python - <<'PY'
import os
import subprocess
import sys
from pathlib import Path

files = sorted(Path(os.environ["COMPANION_ROOT"]).glob("chapters/**/*.py"))
if not files:
    raise SystemExit("No chapter Python files to check")
subprocess.run([sys.executable, "-m", "py_compile", *map(str, files)], check=True)
PY
```

For the tooling tests, install `pytest` and run `python -m pytest` from `tools/`. See [TOOLING.md](TOOLING.md) for excerpt alignment rules and fixture examples.
