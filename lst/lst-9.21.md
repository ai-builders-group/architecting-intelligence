# Document lifecycle ingestion events (lst-9.21)

Defines frozen document events with tenant scope, content, metadata, provenance, and schema version fields.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.21.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.21` writes `lst_9_21.py`. Then `from lst_9_21 import IngestionEvent, EventType`.
- **File:** [chapters/ch09/lst-9.21.py](../chapters/ch09/lst-9.21.py) (chapter 9)
