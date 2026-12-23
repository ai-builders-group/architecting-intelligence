# Structured critique for agent cycles (lst-5.9)

Uses a structured model critique to update the latest thought, token and cost totals, and completion or retry state.

## Known problems

- **5.9** doesn't count the tokens of a call that gives no usable verdict (a refusal, an empty reply or a cut-off one). **5.13** misses them for a refusal or a cut-off reply.
- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (OpenAI).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:**
  - `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
  - A reaction to `JudgeRefused`: it's raised when the model refuses.
- **Use it in your code:** `python tools/get_listing.py lst-5.9` writes `lst_5_9.py`. Then `from lst_5_9 import critic_node, CritiqueResult`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-1-8).
- **File:** [chapters/ch05/lst-5.9.py](../chapters/ch05/lst-5.9.py) (chapter 5)

## Also good to know

- The costs use fixed prices: $0.10 and $0.50 per million tokens. Put in the current prices of your model.
