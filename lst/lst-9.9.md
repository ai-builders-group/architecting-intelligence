# Late chunking with memory estimates (lst-9.9)

Estimates attention memory, rejects oversized workloads, and pools contextual token embeddings into text chunks with IDs built from the tenant, document, and text.

## Known problems

- **9.9** refuses a document that is longer than the model can read. Split it first.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `numpy`, `pydantic`, `torch` and `transformers`).
- **Check that it loads:** `python chapters/ch09/lst-9.9.py`
- **Import it:** save the code in your project as `lst_9_9.py`, then `from lst_9_9 import MemorySafeLateChunker`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.9.py](../chapters/ch09/lst-9.9.py) (chapter 9)
