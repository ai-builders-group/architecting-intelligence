# Event log replay controller (lst-9.23)

Replays document events, applies tombstones, parks erased records, and stops at the offset of an ordinary processing failure.

## Known problems

- **9.23** calls `read_from_offset` once. If your reader returns only one batch, the replay ends there and reports success, and the rest is missing from the index. Let the reader go on to the end of the log.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.21](lst-9.21.md) and [lst-9.22](lst-9.22.md) above it, in this order, in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:** Your own `EventLogReader`: the file defines only what it must offer.
- **Use it in your code:** `python tools/get_listing.py lst-9.23` writes `lst_9_23.py`. Then `from lst_9_23 import ReplayController`.
- **File:** [chapters/ch09/lst-9.23.py](../chapters/ch09/lst-9.23.py) (chapter 9)
