# Metadata retrieval debugging and correction (lst-9.20)

Compares filtered and diagnostic searches, identifies mismatched metadata, and records corrections before updating the index.

## Known problems

- **9.20** checks only the tenant. Anyone in it can change every field of a chunk with `submit_correction`, access groups included, and read the stored values with `diagnose_null_result`. Check the permission before both.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Your vector database and a store for the audits.
- **Check that it loads:** `python chapters/ch09/lst-9.20.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.20` writes `lst_9_20.py`. Then `from lst_9_20 import MetadataDebugger, passes_filter`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-20).
- **File:** [chapters/ch09/lst-9.20.py](../chapters/ch09/lst-9.20.py) (chapter 9)
