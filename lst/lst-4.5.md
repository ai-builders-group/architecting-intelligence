# Embedding-based complexity classifier (lst-4.5)

Classifies prompts into tiers using sentence embeddings and a mock head, applies temperature scaling, monitors calibration, and splits classifier versions by user.

## Known problems

- **4.5** estimates the calibration error from the midpoint of each bin, as the book explains, so its alarm can differ from the exact formula.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with a Hugging Face model download.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `numpy`, `pydantic`, `sentence-transformers` and `structlog`).
- **Service:** a Hugging Face model download ([setup notes](../docs/SERVICES.md)).
- **You add:** A trained classification head: the one here is mocked.
- **Import it:** save the code in your project as `lst_4_5.py`, then `from lst_4_5 import ComplexityClassifier, ABTestingRouter`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch04/lst-4.5.txt](../chapters/ch04/lst-4.5.txt) (chapter 4)
