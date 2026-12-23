# Retrieval relevance score calibration (lst-9.18)

Trains logistic or isotonic calibration on labeled similarities and converts individual or batched scores into relevance probabilities.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pydantic` and `scikit-learn`).
- **You add:** Labelled similarities to train on.
- **Check that it loads:** `python chapters/ch09/lst-9.18.py`
- **Import it:** save the code in your project as `lst_9_18.py`, then `from lst_9_18 import RelevanceCalibrator`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.18.py](../chapters/ch09/lst-9.18.py) (chapter 9)
