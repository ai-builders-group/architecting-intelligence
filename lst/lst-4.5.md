# Embedding-based complexity classifier (lst-4.5)

Classifies prompts into tiers using sentence embeddings and a mock head, applies temperature scaling, monitors calibration, and splits classifier versions by user.

## Known problems

- **4.5** estimates the calibration error from the midpoint of each bin, as the book explains, so its alarm can differ from the exact formula.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with a Hugging Face model download.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `numpy`, `pydantic`, `sentence-transformers` and `structlog`).
- **Service:** a Hugging Face model download ([all services](../docs/SERVICES.md)).
- **You add:** A trained classification head: the one here is mocked and never returns Tier 3.
- **Use it in your code:** `python tools/get_listing.py lst-4.5` writes `lst_4_5.py`. Then `from lst_4_5 import ComplexityClassifier, ABTestingRouter`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-5).
- **File:** [chapters/ch04/lst-4.5.txt](../chapters/ch04/lst-4.5.txt) (chapter 4)

## Also good to know

- The default encoder reads only the first 256 word pieces. Classify long prompts in parts, or send them to a higher tier.
