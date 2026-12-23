# Empirical metadata filter selectivity (lst-9.15)

Counts individual metadata values and pairwise occurrences to estimate the fraction of documents matching combined filters.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy` and `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.15.py`
- **Import it:** save the code in your project as `lst_9_15.py`, then `from lst_9_15 import SelectivityHistogram`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.15.py](../chapters/ch09/lst-9.15.py) (chapter 9)
