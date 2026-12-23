# Typed model activity with retries (lst-6.11)

Defines validated model requests and responses, handles retryable API errors, and uses the activity in a content-moderation workflow.

## Known problems

- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI) and a Temporal server.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `openai`, `pydantic`, `structlog` and `temporalio`).
- **Service:** an LLM API key (OpenAI) and a Temporal server ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment. A Temporal worker that registers the workflow and its activities. No file here contains one.
- **Import it:** save the code in your project as `lst_6_11.py`, then `from lst_6_11 import ContentModerationWorkflow, invoke_llm_with_retry`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch06/lst-6.11.py](../chapters/ch06/lst-6.11.py) (chapter 6)
