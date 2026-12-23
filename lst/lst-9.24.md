# Ingestion event metrics wrapper (lst-9.24)

Wraps event processing to report ingestion lag and success or failure counters while preserving raised errors.

## Use it

- **On its own:** No. Put the code of [lst-9.21](lst-9.21.md) and [lst-9.22](lst-9.22.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **You add:** Your own `MetricsBackend`: the file defines only what it must offer.
- **Import it:** save the code in your project as `lst_9_24.py`, then `from lst_9_24 import ProcessorMetrics`. Keep `from __future__ import annotations` as its first line.
- **File:** [chapters/ch09/lst-9.24.py](../chapters/ch09/lst-9.24.py) (chapter 9)
