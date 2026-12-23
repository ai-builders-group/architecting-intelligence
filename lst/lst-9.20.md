# Metadata retrieval debugging and correction (lst-9.20)

Compares filtered and diagnostic searches, identifies mismatched metadata, and records corrections before updating the index.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Your vector database and a store for the audits.
- **Check that it loads:** `python chapters/ch09/lst-9.20.py`
- **Import it:** save the code in your project as `lst_9_20.py`, then `from lst_9_20 import MetadataDebugger, passes_filter`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.20.py](../chapters/ch09/lst-9.20.py) (chapter 9)
