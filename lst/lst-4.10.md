# Semantic routing with model fallback (lst-4.10)

Routes queries by embedding similarity to intent anchors, then uses structured model classification and a support fallback for low confidence.

## Known problems

- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

- **On its own:** No. Put the code of [lst-4.9](lst-4.9.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `numpy`, `openai`, `pydantic` and `sentence-transformers`).
- **Service:** an LLM API key (OpenAI) and a Hugging Face model download ([setup notes](../docs/SERVICES.md)).
- **You add:** `OPENAI_API_KEY` in your environment.
- **Import it:** save the code in your project as `lst_4_10.py`, then `from lst_4_10 import HybridRouter`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch04/lst-4.10.py](../chapters/ch04/lst-4.10.py) (chapter 4)
