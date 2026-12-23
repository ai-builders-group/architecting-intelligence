# Research orchestration with reviewable drafts (lst-1.10)

Builds a research draft from mock search, document reading, and synthesis steps, recording sources and a reasoning chain.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Search, document reading and synthesis: all three are mocked.
- **Check that it loads:** `python chapters/ch01/lst-1.10.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-1.10` writes `lst_1_10.py`. Then `from lst_1_10 import L2Agent, ResearchQuery`.
- **File:** [chapters/ch01/lst-1.10.py](../chapters/ch01/lst-1.10.py) (chapter 1)

## Also good to know

- The confidence of 0.87 and the durations of the steps are fixed. Replace them too.
- `depth` is checked but never used: every query runs one search, one read and one synthesis.
