# Conversation storage with cached embeddings (lst-9.31)

Generates missing embeddings when storing messages and retrieves history scoped by tenant, user, and session.

- **Chapter:** 09
- **Class:** Needs service llm-api-key
- **Needs:** Python 3.12+; `numpy`, `openai`, `pydantic` (`pip install -r requirements/llm.txt`); an LLM API key and a database (see [SERVICES](../docs/SERVICES.md))
- **Run:** `python chapters/ch09/lst-9.31.py`
- **File:** [chapters/ch09/lst-9.31.py](../chapters/ch09/lst-9.31.py)
