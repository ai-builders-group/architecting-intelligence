# Memory source tracing and eviction audit (lst-9.46)

Records token ranges, memory layers, retrieval metadata, pins, and eviction decisions for assembled inference context.

## Use it

- **On its own:** No. Put the code of [lst-9.43](lst-9.43.md) and [lst-9.44](lst-9.44.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `chromadb`, `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **Import it:** save the code in your project as `lst_9_46.py`, then `from lst_9_46 import MemoryTraceCollector`.
- **File:** [chapters/ch09/lst-9.46.py](../chapters/ch09/lst-9.46.py) (chapter 9)
