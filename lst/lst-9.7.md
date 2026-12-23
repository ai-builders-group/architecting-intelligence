# Adaptive semantic text splitting (lst-9.7)

Splits at local minima in sentence embedding similarity and applies recursive splitting when estimated chunk size exceeds a limit.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `langchain-text-splitters`, `numpy`, `pydantic` and `sentence-transformers`).
- **Service:** a Hugging Face model download ([all services](../docs/SERVICES.md)).
- **Check that it loads:** `python chapters/ch09/lst-9.7.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.7` writes `lst_9_7.py`. Then `from lst_9_7 import AdaptiveSemanticSplitter`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-7).
- **File:** [chapters/ch09/lst-9.7.py](../chapters/ch09/lst-9.7.py) (chapter 9)

## Also good to know

- `max_tokens` counts words, and the default model `all-MiniLM-L6-v2` reads only about 256 word pieces: if you embed longer chunks with it, their end is ignored. Set the limit below that of your model.
