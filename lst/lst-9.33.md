# Offline relevance calibration parameters (lst-9.33)

Trains logistic or isotonic mappings offline and applies exported parameters at runtime without retraining.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pydantic` and `scikit-learn`).
- **You add:** Labelled similarities to train on.
- **Check that it loads:** `python chapters/ch09/lst-9.33.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.33` writes `lst_9_33.py`. Then `from lst_9_33 import CalibrationTrainer, StaticCalibrator`.
- **File:** [chapters/ch09/lst-9.33.py](../chapters/ch09/lst-9.33.py) (chapter 9)

## Also good to know

- Every export says `golden_v2.0`. Set `trained_on_dataset` to your own dataset after the training.
