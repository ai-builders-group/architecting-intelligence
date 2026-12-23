# Visual page complexity routing (lst-9.1)

Combines a vision classifier with text density and column heuristics to route pages among OCR and vision extraction pipelines.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `numpy`, `pillow`, `pydantic`, `safetensors`, `torch` and `torchvision`).
- **You add:** A trained model file: none comes with this repository.
- **Check that it loads:** `python chapters/ch09/lst-9.1.py`
- **Import it:** save the code in your project as `lst_9_1.py`, then `from lst_9_1 import LightweightTriageClassifier`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.1.py](../chapters/ch09/lst-9.1.py) (chapter 9)
