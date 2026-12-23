# Confidence gated metadata filter extraction (lst-9.17)

Extracts structured filters through an LLM, maps department values, parses dates, and selects hard, soft, or no filtering.

## Known problems

- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.16](lst-9.16.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:**
  - `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
  - `valid_from` and `valid_to` on every stored chunk: a hard filter on these dates drops chunks without them, without an error.
  - One time zone for all dates: this file returns them without a zone, while the default end in [lst-9.16](lst-9.16.md) is in UTC.
- **Use it in your code:** `python tools/get_listing.py lst-9.17` writes `lst_9_17.py`. Then `from lst_9_17 import ConfidenceGatedIntentExtractor`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-9-16), [December 23, 2026](../CHANGELOG.md#entry-4-10) and [December 23, 2026](../CHANGELOG.md#entry-1-8).
- **File:** [chapters/ch09/lst-9.17.py](../chapters/ch09/lst-9.17.py) (chapter 9)

## Also good to know

- Put today's date into the system prompt: without it, the model guesses what "last month" means, and the guess can become a hard filter.
- Put your own departments into the prompt and into `DepartmentMapper` ([lst-9.16](lst-9.16.md)): the seven here are examples, and a wrong one filters out your documents.
- A date with `==` matches midnight only. Turn it into a range from the start to the end of that day.
- `corpus_stats` is never used. Put what the model should know about your documents into the system prompt.
