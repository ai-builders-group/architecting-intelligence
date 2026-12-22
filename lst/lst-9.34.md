# Topic shift detection and summarization limits (lst-9.34)

Compares query and history embeddings to detect topic changes, then queues summaries subject to cooldown and hourly limits.

- **Chapter:** 09
- **Class:** Needs service llm-api-key
- **Needs:** Python 3.12+; `numpy`, `openai`, `pydantic` (`pip install -r requirements/llm.txt`); an LLM API key and a message queue (see [SERVICES](../docs/SERVICES.md)); a message store such as [lst-9.31](lst-9.31.md)
- **Run:** `python chapters/ch09/lst-9.34.py`
- **File:** [chapters/ch09/lst-9.34.py](../chapters/ch09/lst-9.34.py)
