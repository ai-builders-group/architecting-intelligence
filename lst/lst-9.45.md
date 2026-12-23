# Conversation summaries with fact verification (lst-9.45)

Extracts facts, generates summaries, verifies preservation with exact matching and model judgments, and falls back to raw history after retries.

## Known problems

- **9.45** compares values only, so two swapped amounts can pass. It knows IDs, dates and amounts only in some formats: `$500` or `12%`, but not "500 euros" or a bare order number.
- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.43](lst-9.43.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment before the file loads, because it creates its client then.
- **Use it in your code:** `python tools/get_listing.py lst-9.45` writes `lst_9_45.py`. Then `from lst_9_45 import VerifiedSummarizer, FactExtractor`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-45) and [December 23, 2026](../CHANGELOG.md#entry-1-8).
- **File:** [chapters/ch09/lst-9.45.py](../chapters/ch09/lst-9.45.py) (chapter 9)
