# Memory source tracing and eviction audit (lst-9.46)

Records token ranges, memory layers, retrieval metadata, pins, and eviction decisions for assembled inference context.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.43](lst-9.43.md) and [lst-9.44](lst-9.44.md) above it, in this order, in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `chromadb`, `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **Use it in your code:** `python tools/get_listing.py lst-9.46` writes `lst_9_46.py`. Then `from lst_9_46 import MemoryTraceCollector`.
- **File:** [chapters/ch09/lst-9.46.py](../chapters/ch09/lst-9.46.py) (chapter 9)

## Also good to know

- Fill `l3_query_embedding`, `l3_candidates_count` and `l3_returned_count` yourself: nothing here does.
- A second `record_eviction` overwrites the first, and an envelope from the archive is recorded only with the ID of its anchor message.
