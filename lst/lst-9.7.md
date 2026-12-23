# Adaptive semantic text splitting (lst-9.7)

Splits at local minima in sentence embedding similarity and applies recursive splitting when estimated chunk size exceeds a limit.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `langchain-text-splitters`, `numpy`, `pydantic` and `sentence-transformers`).
- **Check that it loads:** `python chapters/ch09/lst-9.7.py`
- **Import it:** save the code in your project as `lst_9_7.py`, then `from lst_9_7 import AdaptiveSemanticSplitter`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.7.py](../chapters/ch09/lst-9.7.py) (chapter 9)
