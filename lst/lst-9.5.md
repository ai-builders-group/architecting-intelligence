# Image quality confidence calibration (lst-9.5)

Measures image quality, applies confidence penalties, and optionally calibrates adjusted scores using logistic or isotonic regression.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pillow`, `pydantic`, `scikit-learn` and `scipy`).
- **Check that it loads:** `python chapters/ch09/lst-9.5.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.5` writes `lst_9_5.py`. Then `from lst_9_5 import ConfidenceCalibrator, ImageQualityMetrics`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-5).
- **File:** [chapters/ch09/lst-9.5.py](../chapters/ch09/lst-9.5.py) (chapter 9)

## Also good to know

- An image without DPI data counts as 72 DPI, so in [lst-9.3](lst-9.3.md) every such page goes to the tiebreaker and to a person. Set the real DPI on the image first.
