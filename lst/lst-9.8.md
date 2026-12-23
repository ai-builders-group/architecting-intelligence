# Document summaries prepended for embeddings (lst-9.8)

Generates a document summary, prepends it when embedding each chunk, stores the original text separately, and builds chunk IDs from the tenant, document, and text.

## Known problems

- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `langchain-text-splitters`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:**
  - `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
  - `tenant_id` from the signed-in session, and your own `document_id`.
  - When a document changes, delete its old chunks whose IDs the new run didn't return.
- **Use it in your code:** `python tools/get_listing.py lst-9.8` writes `lst_9_8.py`. Then `from lst_9_8 import ContextualPrependSplitter`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-8) and [December 23, 2026](../CHANGELOG.md#entry-1-8).
- **File:** [chapters/ch09/lst-9.8.py](../chapters/ch09/lst-9.8.py) (chapter 9)
