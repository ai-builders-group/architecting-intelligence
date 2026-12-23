# Event batch summarization (lst-11.14)

Sorts events, requests a summary from an injected language model, and computes a centroid embedding with sample event references.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-11.12](lst-11.12.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy` and `pydantic`).
- **You add:** Your own model client: the file defines only what it must offer.
- **Use it in your code:** `python tools/get_listing.py lst-11.14` writes `lst_11_14.py`. Then `from lst_11_14 import aggregate_events`.
- **File:** [chapters/ch11/lst-11.14.py](../chapters/ch11/lst-11.14.py) (chapter 11)

## Also good to know

- `batch_window_minutes` is never used: all events that you pass become one batch. Split them by time yourself.
