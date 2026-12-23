# Event driven document embedding processor (lst-9.22)

Chunks and embeds document events, upserts tenant scoped chunks, removes stale content, and handles deletions and destroyed keys.

## Use it

- **On its own:** No. Put the code of [lst-9.21](lst-9.21.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment. Your own `VectorStore`, `PayloadReader` and `KeyStore`: the file defines only what they must offer.
- **Import it:** save the code in your project as `lst_9_22.py`, then `from lst_9_22 import KappaStreamProcessor`. Keep `from __future__ import annotations` as its first line.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.22.py](../chapters/ch09/lst-9.22.py) (chapter 9)
