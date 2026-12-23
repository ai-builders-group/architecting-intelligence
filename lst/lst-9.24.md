# Ingestion event metrics wrapper (lst-9.24)

Wraps event processing to report ingestion lag and success or failure counters while preserving raised errors.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.21](lst-9.21.md) and [lst-9.22](lst-9.22.md) above it, in this order, in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:** Your own `MetricsBackend`: the file defines only what it must offer.
- **Use it in your code:** `python tools/get_listing.py lst-9.24` writes `lst_9_24.py`. Then `from lst_9_24 import ProcessorMetrics`.
- **File:** [chapters/ch09/lst-9.24.py](../chapters/ch09/lst-9.24.py) (chapter 9)
