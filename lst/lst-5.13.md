# Syntax and semantic output evaluation (lst-5.13)

Checks requested JSON syntax before model-based semantic evaluation, returning critiques and state updates for failures or successful validation.

## Known problems

- **5.9** doesn't count the tokens of a call that gives no usable verdict (a refusal, an empty reply or a cut-off one). **5.13** misses them for a refusal or a cut-off reply.
- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

- **On its own:** No. Put the code of [lst-5.11](lst-5.11.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
- **Import it:** save the code in your project as `lst_5_13.py`, then `from lst_5_13 import reflection_evaluator_node`. Keep `from __future__ import annotations` as its first line.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch05/lst-5.13.py](../chapters/ch05/lst-5.13.py) (chapter 5)
