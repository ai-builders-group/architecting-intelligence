# Late chunking with memory estimates (lst-9.9)

Estimates attention memory, rejects oversized workloads, and pools contextual token embeddings into text chunks with IDs built from the tenant, document, and text.

- **Chapter:** 09
- **Class:** Runs on its own
- **Needs:** Python 3.12+; `numpy`, `pydantic`, `torch`, `transformers` (`pip install -r requirements/ml.txt`); for the default settings, a GPU and `flash-attn`
- **Run:** `python chapters/ch09/lst-9.9.py`
- **File:** [chapters/ch09/lst-9.9.py](../chapters/ch09/lst-9.9.py)
