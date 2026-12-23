# Document lifecycle ingestion events (lst-9.21)

Defines frozen document events with tenant scope, content, metadata, provenance, and schema version fields.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.21.py`
- **Import it:** save the code in your project as `lst_9_21.py`, then `from lst_9_21 import IngestionEvent, EventType`.
- **File:** [chapters/ch09/lst-9.21.py](../chapters/ch09/lst-9.21.py) (chapter 9)
