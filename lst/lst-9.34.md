# Topic shift detection and summarization limits (lst-9.34)

Compares query and history embeddings to detect topic changes, then queues summaries subject to cooldown and hourly limits.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI), a message queue and a message store.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI), a message queue and a message store ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
- **Import it:** save the code in your project as `lst_9_34.py`, then `from lst_9_34 import TopicShiftDetector, SummarizationRateLimiter`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.34.py](../chapters/ch09/lst-9.34.py) (chapter 9)
