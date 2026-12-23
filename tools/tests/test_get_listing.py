"""tools/get_listing.py: one importable file, with everything a listing builds on."""

import get_listing
import pytest

from companion_tooling.reader_pages import FUTURE

ROWS = {r.id: r for r in get_listing.load_inventory(get_listing.REPO / "tools/inventory.tsv")}
TABLE = get_listing.load_tsv(
    get_listing.REPO / "tools/listing_notes.tsv", get_listing.NOTE_COLUMNS, blank_ok=True
)
IMPORTABLE = [item for item, cells in TABLE.items() if cells[1]]


@pytest.mark.parametrize("listing", IMPORTABLE)
def test_the_file_compiles_and_keeps_every_line(listing):
    code, ids = get_listing.joined(listing)
    compile(code, listing, "exec")  # refuses a `from __future__` that isn't at the top
    assert ids[-1] == listing
    kept = [line for line in code.splitlines() if line != FUTURE]
    at = 0
    for item in ids:
        text = (get_listing.REPO / ROWS[item].full_path).read_text(encoding="utf-8")
        for line in text.splitlines():
            if line != FUTURE:
                at = kept.index(line, at) + 1


def test_it_writes_once_and_never_overwrites(tmp_path, capsys):
    assert get_listing.main(["5.12", "--to", str(tmp_path)]) == 0
    first = (tmp_path / "lst_5_12.py").read_text(encoding="utf-8")
    assert first.startswith(FUTURE + "\n") and first.count(FUTURE) == 1
    (tmp_path / "lst_5_12.py").write_text("mine", encoding="utf-8")
    assert get_listing.main(["lst-5.12", "--to", str(tmp_path)]) == 1
    assert (tmp_path / "lst_5_12.py").read_text(encoding="utf-8") == "mine"
    assert "already there" in capsys.readouterr().err


@pytest.mark.parametrize("listing", ["5.5", "5.18", "2.18"])
def test_it_says_why_it_writes_nothing(listing, tmp_path, capsys):
    assert get_listing.main([listing, "--to", str(tmp_path)]) == 1
    assert list(tmp_path.iterdir()) == [] and f"lst-{listing}" in capsys.readouterr().err
