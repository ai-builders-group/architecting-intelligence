# Topic shift detection and summarization limits (lst-9.34)

Compares query and history embeddings to detect topic changes, then queues summaries subject to cooldown and hourly limits.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI), a message queue and a message store.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI), a message queue and a message store ([all services](../docs/SERVICES.md)).
- **You add:**
  - `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
  - A call before you store the question, or the question matches itself.
  - A `session_id` that is unique across all tenants, and a queue that drops duplicates.
- **Use it in your code:** `python tools/get_listing.py lst-9.34` writes `lst_9_34.py`. Then `from lst_9_34 import TopicShiftDetector, SummarizationRateLimiter`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-31).
- **File:** [chapters/ch09/lst-9.34.py](../chapters/ch09/lst-9.34.py) (chapter 9)

## Also good to know

- The pause and the hourly limit are counted in one process and start again after a restart. With several processes, keep them in a shared store.
