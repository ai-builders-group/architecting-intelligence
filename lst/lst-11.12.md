# Event signals and summary batches (lst-11.12)

Defines timestamped event signals with deterministic content hashes and batch summaries with centroid embeddings and sample event references.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch11/lst-11.12.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-11.12` writes `lst_11_12.py`. Then `from lst_11_12 import EventSignal, SignalBatch`.
- **Copied it before?** What changed and what to do: [DATE-NOT-SET](../CHANGELOG.md#entry-11-12).
- **File:** [chapters/ch11/lst-11.12.py](../chapters/ch11/lst-11.12.py) (chapter 11)
