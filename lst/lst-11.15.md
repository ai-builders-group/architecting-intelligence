# Recent and historical event retrieval (lst-11.15)

Retrieves recent events and archived batches concurrently, blends cosine similarity on one [0, 1] scale with temporal decay, and returns the highest-scoring results.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-11.12](lst-11.12.md) and [lst-11.13](lst-11.13.md) above it, in this order, in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `faiss-cpu`, `numpy` and `pydantic`).
- **Service:** PostgreSQL with pgvector ([all services](../docs/SERVICES.md)).
- **You add:** The `signal_batches` table: no file here creates it.
- **Use it in your code:** `python tools/get_listing.py lst-11.15` writes `lst_11_15.py`. Then `from lst_11_15 import StreamRetriever`.
- **Copied it before?** What changed and what to do: [DATE-NOT-SET](../CHANGELOG.md#entry-11-15) and [December 23, 2026](../CHANGELOG.md#entry-11-13).
- **File:** [chapters/ch11/lst-11.15.py](../chapters/ch11/lst-11.15.py) (chapter 11)
