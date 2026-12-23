# Semantic similarity assertions (lst-1.5)

Compares sentence embeddings with cosine similarity and raises an assertion when text similarity falls below a threshold.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with a Hugging Face model download.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `numpy` and `sentence-transformers`).
- **Service:** a Hugging Face model download ([all services](../docs/SERVICES.md)).
- **Use it in your code:** `python tools/get_listing.py lst-1.5` writes `lst_1_5.py`. Then `from lst_1_5 import assert_semantic_match, semantic_similarity`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-1-3).
- **File:** [chapters/ch01/lst-1.5.py](../chapters/ch01/lst-1.5.py) (chapter 1)

## Also good to know

- The model reads only the first 256 word pieces. Compare long texts in parts, or a difference near the end goes unnoticed.
