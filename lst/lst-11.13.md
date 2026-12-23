# In-memory event vector buffer (lst-11.13)

Stores unit-length event embeddings in a Faiss index, skips duplicate hashes, filters search results by time, and returns cosine similarity clamped to [0, 1].

## Use it

- **On its own:** No. Put the code of [lst-11.12](lst-11.12.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `faiss-cpu`, `numpy` and `pydantic`).
- **Import it:** save the code in your project as `lst_11_13.py`, then `from lst_11_13 import HotBuffer`. Keep `from __future__ import annotations` as its first line.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch11/lst-11.13.py](../chapters/ch11/lst-11.13.py) (chapter 11)
