# Versioned metadata and department mapping (lst-9.16)

Defines filterable document metadata, including when content was written and when it applies, and maps department names across schema versions to canonical values.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.16.py`
- **Import it:** save the code in your project as `lst_9_16.py`, then `from lst_9_16 import FilterableMetadata, DepartmentMapper`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.16.py](../chapters/ch09/lst-9.16.py) (chapter 9)
