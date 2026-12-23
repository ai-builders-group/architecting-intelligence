# Context packing by calibrated relevance (lst-9.19)

Packs retrieval candidates within a token budget using relevance density, recency boosts, and source diversity penalties.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.18](lst-9.18.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pydantic` and `scikit-learn`).
- **Use it in your code:** `python tools/get_listing.py lst-9.19` writes `lst_9_19.py`. Then `from lst_9_19 import ContextAssembler, RetrievalCandidate`.
- **File:** [chapters/ch09/lst-9.19.py](../chapters/ch09/lst-9.19.py) (chapter 9)

## Also good to know

- `assemble` never calls the calibrator that you pass in. Fill `calibrated_relevance` yourself first.
- The limit of 0.3 is fixed. Uncalibrated scores from [lst-9.18](lst-9.18.md) are at least 0.5 for every positive similarity, so hardly anything is dropped; with calibrated ones, everything can be. Set it from your own data.
- It changes the scores of your candidates. Pass fresh copies each time, or the bonus for new documents adds up.
