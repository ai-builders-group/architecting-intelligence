# Research orchestration with reviewable drafts (lst-1.10)

Builds a research draft from mock search, document reading, and synthesis steps, recording sources and a reasoning chain.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Search, document reading and synthesis: all three are mocked.
- **Check that it loads:** `python chapters/ch01/lst-1.10.py`
- **Import it:** save the code in your project as `lst_1_10.py`, then `from lst_1_10 import L2Agent, ResearchQuery`.
- **File:** [chapters/ch01/lst-1.10.py](../chapters/ch01/lst-1.10.py) (chapter 1)
