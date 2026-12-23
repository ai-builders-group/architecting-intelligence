# Empirical metadata filter selectivity (lst-9.15)

Counts individual metadata values and pairwise occurrences to estimate the fraction of documents matching combined filters.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy` and `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.15.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.15` writes `lst_9_15.py`. Then `from lst_9_15 import SelectivityHistogram`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-15).
- **File:** [chapters/ch09/lst-9.15.py](../chapters/ch09/lst-9.15.py) (chapter 9)
