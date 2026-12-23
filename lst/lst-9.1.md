# Visual page complexity routing (lst-9.1)

Combines a vision classifier with text density and column heuristics to route pages among OCR and vision extraction pipelines.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `numpy`, `pillow`, `pydantic`, `safetensors`, `torch` and `torchvision`).
- **You add:** A trained model file: none comes with this repository.
- **Check that it loads:** `python chapters/ch09/lst-9.1.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.1` writes `lst_9_1.py`. Then `from lst_9_1 import LightweightTriageClassifier`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-1).
- **File:** [chapters/ch09/lst-9.1.py](../chapters/ch09/lst-9.1.py) (chapter 9)

## Also good to know

- A page with one column and a chart always goes to `fast_ocr`, and the chart is lost. So does a page with a table if `text_density` is above 0.5. Change the weights or the thresholds.
