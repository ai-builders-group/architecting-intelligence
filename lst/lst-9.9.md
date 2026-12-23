# Late chunking with memory estimates (lst-9.9)

Estimates attention memory, rejects oversized workloads, and pools contextual token embeddings into text chunks with IDs built from the tenant, document, and text.

## Known problems

- **9.9** refuses a document that is longer than the model can read. Split it first.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `numpy`, `pydantic`, `torch` and `transformers`).
- **Service:** a Hugging Face model download ([all services](../docs/SERVICES.md)).
- **You add:**
  - `tenant_id` from the signed-in session, and your own `document_id`.
  - `use_flash_attention=False` if you have no GPU.
  - When a document changes, delete its old chunks whose IDs the new run didn't return.
- **Check that it loads:** `python chapters/ch09/lst-9.9.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.9` writes `lst_9_9.py`. Then `from lst_9_9 import MemorySafeLateChunker`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-8).
- **File:** [chapters/ch09/lst-9.9.py](../chapters/ch09/lst-9.9.py) (chapter 9)

## Also good to know

- With the default settings, the memory check never stops anything: it estimates at most about 2,700 MB against a limit of 12,000. Measure on your own GPU.
