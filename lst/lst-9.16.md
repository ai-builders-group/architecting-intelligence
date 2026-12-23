# Versioned metadata and department mapping (lst-9.16)

Defines filterable document metadata, including when content was written and when it applies, and maps department names across schema versions to canonical values.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - `valid_from` and `valid_to` on every stored chunk: a hard filter on these dates drops chunks without them, without an error. The class fills in the document's date and 9999-12-31 if you give none.
  - One time zone for all dates: the default end is in UTC, while [lst-9.17](lst-9.17.md) returns dates without a zone.
- **Check that it loads:** `python chapters/ch09/lst-9.16.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.16` writes `lst_9_16.py`. Then `from lst_9_16 import FilterableMetadata, DepartmentMapper`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-9-16).
- **File:** [chapters/ch09/lst-9.16.py](../chapters/ch09/lst-9.16.py) (chapter 9)
