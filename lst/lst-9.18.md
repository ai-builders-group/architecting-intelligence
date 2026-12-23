# Retrieval relevance score calibration (lst-9.18)

Trains logistic or isotonic calibration on labeled similarities and converts individual or batched scores into relevance probabilities.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pydantic` and `scikit-learn`).
- **You add:** Labelled similarities to train on. Until then the scores are only a rough estimate, marked `uncalibrated`.
- **Check that it loads:** `python chapters/ch09/lst-9.18.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.18` writes `lst_9_18.py`. Then `from lst_9_18 import RelevanceCalibrator`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-18).
- **File:** [chapters/ch09/lst-9.18.py](../chapters/ch09/lst-9.18.py) (chapter 9)
