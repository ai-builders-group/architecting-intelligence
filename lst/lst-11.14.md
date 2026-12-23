# Event batch summarization (lst-11.14)

Sorts events, requests a summary from an injected language model, and computes a centroid embedding with sample event references.

## Use it

- **On its own:** No. Put the code of [lst-11.12](lst-11.12.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy` and `pydantic`).
- **You add:** Your own model client: the file defines only what it must offer.
- **Import it:** save the code in your project as `lst_11_14.py`, then `from lst_11_14 import aggregate_events`.
- **File:** [chapters/ch11/lst-11.14.py](../chapters/ch11/lst-11.14.py) (chapter 11)
