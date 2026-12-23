# Context packing by calibrated relevance (lst-9.19)

Packs retrieval candidates within a token budget using relevance density, recency boosts, and source diversity penalties.

## Use it

- **On its own:** No. Put the code of [lst-9.18](lst-9.18.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pydantic` and `scikit-learn`).
- **Import it:** save the code in your project as `lst_9_19.py`, then `from lst_9_19 import ContextAssembler, RetrievalCandidate`.
- **File:** [chapters/ch09/lst-9.19.py](../chapters/ch09/lst-9.19.py) (chapter 9)
