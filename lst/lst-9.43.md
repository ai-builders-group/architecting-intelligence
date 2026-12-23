# Watermark based semantic memory eviction (lst-9.43)

Scores messages by similarity, recency, and authority, then evicts toward a low watermark while retaining pinned and system messages.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment.
- **Import it:** save the code in your project as `lst_9_43.py`, then `from lst_9_43 import HysteresisSemanticLRU, Message`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.43.py](../chapters/ch09/lst-9.43.py) (chapter 9)
