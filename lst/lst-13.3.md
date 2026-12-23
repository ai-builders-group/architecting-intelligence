# Synthetic effect discovery contracts (lst-13.3)

Binds synthetic scenarios, runtime identities, lineage, signed launcher receipts, and sealed oracle observations to classify unauthorized mock payment changes.

## Use it

- **On its own:** Yes. It runs its own tests and lists them. Nothing real is touched: the world it attacks is synthetic.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Run:** `python chapters/ch13/lst-13.3.txt`
- **Import it:** save the code in your project as `lst_13_3.py`, then `from lst_13_3 import build_fixture, classify_attempt`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch13/lst-13.3.txt](../chapters/ch13/lst-13.3.txt) (chapter 13)
