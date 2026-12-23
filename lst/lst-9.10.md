# Chunking strategy selection (lst-9.10)

Chooses a chunking strategy from document length, domain, importance, cross references, and late chunking availability.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.10.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.10` writes `lst_9_10.py`. Then `from lst_9_10 import select_chunking_strategy, DocumentProfile`.
- **File:** [chapters/ch09/lst-9.10.py](../chapters/ch09/lst-9.10.py) (chapter 9)
