# Document summaries prepended for embeddings (lst-9.8)

Generates a document summary, prepends it when embedding each chunk, stores the original text separately, and builds chunk IDs from the tenant, document, and text.

## Known problems

- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `langchain-text-splitters`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
- **Import it:** save the code in your project as `lst_9_8.py`, then `from lst_9_8 import ContextualPrependSplitter`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.8.py](../chapters/ch09/lst-9.8.py) (chapter 9)
