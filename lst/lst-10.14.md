# Hybrid retrieval configuration and result schemas (lst-10.14)

Defines validated retrieval thresholds, timeouts, source rankings, and fused results that record dense and sparse scores.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch10/lst-10.14.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-10.14` writes `lst_10_14.py`. Then `from lst_10_14 import RetrievalConfig, FusedResult`.
- **File:** [chapters/ch10/lst-10.14.py](../chapters/ch10/lst-10.14.py) (chapter 10)
