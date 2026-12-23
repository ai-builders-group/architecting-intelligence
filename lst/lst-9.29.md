# Context layers and token budgets (lst-9.29)

Defines context priorities and token reservations, counts tokens, and checks whether an allocation fits the model window.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `tiktoken`).
- **Check that it loads:** `python chapters/ch09/lst-9.29.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.29` writes `lst_9_29.py`. Then `from lst_9_29 import ContextBudget, ContextLayer`.
- **File:** [chapters/ch09/lst-9.29.py](../chapters/ch09/lst-9.29.py) (chapter 9)

## Also good to know

- `validate_allocation` ignores `safety_margin`. Subtract it yourself if you need the reserve.
