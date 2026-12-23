# Event log replay controller (lst-9.23)

Replays document events, applies tombstones, parks erased records, and stops at the offset of an ordinary processing failure.

## Use it

- **On its own:** No. Put the code of [lst-9.21](lst-9.21.md) and [lst-9.22](lst-9.22.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **You add:** Your own `EventLogReader`: the file defines only what it must offer.
- **Import it:** save the code in your project as `lst_9_23.py`, then `from lst_9_23 import ReplayController`. Keep `from __future__ import annotations` as its first line.
- **File:** [chapters/ch09/lst-9.23.py](../chapters/ch09/lst-9.23.py) (chapter 9)
