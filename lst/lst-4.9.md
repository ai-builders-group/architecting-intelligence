# Structured intent routing schema (lst-4.9)

Defines customer-support intent categories, a validated routing result with extracted entities, and a system prompt for classification.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch04/lst-4.9.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-4.9` writes `lst_4_9.py`. Then `from lst_4_9 import RoutingDecision, IntentClass`.
- **File:** [chapters/ch04/lst-4.9.py](../chapters/ch04/lst-4.9.py) (chapter 4)
