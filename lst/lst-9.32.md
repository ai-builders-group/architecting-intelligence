# Semantic conversation thread pruning (lst-9.32)

Groups messages into threads, scores cached embeddings against the current query, and retains relevant threads within a token budget.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai`, `pydantic` and `tiktoken`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
- **Use it in your code:** `python tools/get_listing.py lst-9.32` writes `lst_9_32.py`. Then `from lst_9_32 import SemanticLRU, ConversationThread`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-31).
- **File:** [chapters/ch09/lst-9.32.py](../chapters/ch09/lst-9.32.py) (chapter 9)

## Also good to know

- `prune` can drop the latest messages, for example a short question, and a thread longer than the budget goes as a whole. Keep the last few messages yourself, and prune only the older ones.
