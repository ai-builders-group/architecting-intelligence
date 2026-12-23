# Semantic similarity assertions (lst-1.5)

Compares sentence embeddings with cosine similarity and raises an assertion when text similarity falls below a threshold.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with a Hugging Face model download.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `numpy` and `sentence-transformers`).
- **Service:** a Hugging Face model download ([setup notes](../docs/SERVICES.md)).
- **Import it:** save the code in your project as `lst_1_5.py`, then `from lst_1_5 import assert_semantic_match, semantic_similarity`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch01/lst-1.5.py](../chapters/ch01/lst-1.5.py) (chapter 1)
