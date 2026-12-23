# Image quality confidence calibration (lst-9.5)

Measures image quality, applies confidence penalties, and optionally calibrates adjusted scores using logistic or isotonic regression.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pillow`, `pydantic`, `scikit-learn` and `scipy`).
- **Check that it loads:** `python chapters/ch09/lst-9.5.py`
- **Import it:** save the code in your project as `lst_9_5.py`, then `from lst_9_5 import ConfidenceCalibrator, ImageQualityMetrics`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.5.py](../chapters/ch09/lst-9.5.py) (chapter 9)
