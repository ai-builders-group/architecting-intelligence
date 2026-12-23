# Conversation storage with cached embeddings (lst-9.31)

Generates missing embeddings when storing messages and retrieves history scoped by tenant, user, and session.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI) and a database.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) and a database ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then. Your database connection.
- **Import it:** save the code in your project as `lst_9_31.py`, then `from lst_9_31 import MessageStore, Message`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.31.py](../chapters/ch09/lst-9.31.py) (chapter 9)
