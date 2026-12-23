# Context layers and token budgets (lst-9.29)

Defines context priorities and token reservations, counts tokens, and checks whether an allocation fits the model window.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `tiktoken`).
- **Check that it loads:** `python chapters/ch09/lst-9.29.py`
- **Import it:** save the code in your project as `lst_9_29.py`, then `from lst_9_29 import ContextBudget, ContextLayer`.
- **File:** [chapters/ch09/lst-9.29.py](../chapters/ch09/lst-9.29.py) (chapter 9)
