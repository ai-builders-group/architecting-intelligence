# Watermark based semantic memory eviction (lst-9.43)

Scores messages by similarity, recency, and authority, then evicts toward a low watermark while retaining pinned and system messages.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:**
  - `OPENAI_API_KEY` in your environment.
  - One call of `evict` per turn: every call counts one turn off each pin.
- **Use it in your code:** `python tools/get_listing.py lst-9.43` writes `lst_9_43.py`. Then `from lst_9_43 import HysteresisSemanticLRU, Message`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-43).
- **File:** [chapters/ch09/lst-9.43.py](../chapters/ch09/lst-9.43.py) (chapter 9)

## Also good to know

- `pin_retrieved_envelopes` and `pin_duration_turns` are never read here. Set the length in `RetrievalWindow` ([lst-9.44](lst-9.44.md)).
