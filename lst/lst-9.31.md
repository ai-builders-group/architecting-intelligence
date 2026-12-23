# Conversation storage with cached embeddings (lst-9.31)

Generates missing embeddings when storing messages and retrieves history scoped by tenant, user, and session.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI) and a database.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) and a database ([all services](../docs/SERVICES.md)).
- **You add:**
  - `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
  - Your database connection, with the `insert` and `query` that the file calls, and the `messages` table: no file here creates it. Its `embedding` column must allow NULL.
  - A job that embeds messages with `embedding_dim` 0 again: if the embedding call fails, the message is stored without one, and without an error.
- **Use it in your code:** `python tools/get_listing.py lst-9.31` writes `lst_9_31.py`. Then `from lst_9_31 import MessageStore, Message`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-31).
- **File:** [chapters/ch09/lst-9.31.py](../chapters/ch09/lst-9.31.py) (chapter 9)
