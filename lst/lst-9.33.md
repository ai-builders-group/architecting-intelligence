# Offline relevance calibration parameters (lst-9.33)

Trains logistic or isotonic mappings offline and applies exported parameters at runtime without retraining.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pydantic` and `scikit-learn`).
- **You add:** Labelled similarities to train on.
- **Check that it loads:** `python chapters/ch09/lst-9.33.py`
- **Import it:** save the code in your project as `lst_9_33.py`, then `from lst_9_33 import CalibrationTrainer, StaticCalibrator`.
- **File:** [chapters/ch09/lst-9.33.py](../chapters/ch09/lst-9.33.py) (chapter 9)
