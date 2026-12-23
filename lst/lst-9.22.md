# Event driven document embedding processor (lst-9.22)

Chunks and embeds document events, upserts tenant scoped chunks, removes stale content, and handles deletions and destroyed keys.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.21](lst-9.21.md) above it in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment. Your own `VectorStore`, `PayloadReader` and `KeyStore`: the file defines only what they must offer.
- **Use it in your code:** `python tools/get_listing.py lst-9.22` writes `lst_9_22.py`. Then `from lst_9_22 import KappaStreamProcessor`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-22).
- **File:** [chapters/ch09/lst-9.22.py](../chapters/ch09/lst-9.22.py) (chapter 9)
