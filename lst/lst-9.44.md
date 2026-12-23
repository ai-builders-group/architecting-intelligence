# Archived conversation retrieval with temporal context (lst-9.44)

Archives messages in Chroma and retrieves nearby conversation messages as temporarily pinned envelopes around semantic matches.

## Use it

- **On its own:** No. Put the code of [lst-9.43](lst-9.43.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `chromadb`, `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([setup notes](../docs/SERVICES.md)).
- **Import it:** save the code in your project as `lst_9_44.py`, then `from lst_9_44 import VirtualMemoryPinned, assemble_retrieved_context`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.44.py](../chapters/ch09/lst-9.44.py) (chapter 9)
