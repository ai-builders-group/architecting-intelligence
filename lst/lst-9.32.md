# Semantic conversation thread pruning (lst-9.32)

Groups messages into threads, scores cached embeddings against the current query, and retains relevant threads within a token budget.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai`, `pydantic` and `tiktoken`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
- **Import it:** save the code in your project as `lst_9_32.py`, then `from lst_9_32 import SemanticLRU, ConversationThread`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.32.py](../chapters/ch09/lst-9.32.py) (chapter 9)
