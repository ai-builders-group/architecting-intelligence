# Recent and historical event retrieval (lst-11.15)

Retrieves recent events and archived batches concurrently, blends cosine similarity on one [0, 1] scale with temporal decay, and returns the highest-scoring results.

## Use it

- **On its own:** No. Put the code of [lst-11.12](lst-11.12.md) and [lst-11.13](lst-11.13.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `faiss-cpu`, `numpy` and `pydantic`).
- **Service:** PostgreSQL with pgvector ([setup notes](../docs/SERVICES.md)).
- **You add:** The `signal_batches` table: no file here creates it.
- **Import it:** save the code in your project as `lst_11_15.py`, then `from lst_11_15 import StreamRetriever`. Keep `from __future__ import annotations` as its first line.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch11/lst-11.15.py](../chapters/ch11/lst-11.15.py) (chapter 11)
