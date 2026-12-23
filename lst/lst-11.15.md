# Recent and historical event retrieval (lst-11.15)

Retrieves recent events and archived batches concurrently, blends cosine similarity on one [0, 1] scale with temporal decay, and returns the highest-scoring results.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-11.12](lst-11.12.md) and [lst-11.13](lst-11.13.md) above it, in this order, in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `faiss-cpu`, `numpy` and `pydantic`).
- **Service:** PostgreSQL with pgvector ([all services](../docs/SERVICES.md)).
- **You add:**
  - A filter by tenant and user in the SQL of `_fetch_cold`, and one for [lst-11.13](lst-11.13.md): neither checks who is asking.
  - The `signal_batches` table: `batch_id` and `summary` as `text`, `start_time` and `end_time` as `timestamptz`, `event_count` as `integer`, `representative_embedding` as `vector`, `sample_events` as `text[]` with at most five IDs.
  - The job that fills this table from older events: no file here does. Without it, the search finds no history, without an error.
  - A `time_window_minutes` that reaches back far enough: the default is 60, for the history too.
- **Use it in your code:** `python tools/get_listing.py lst-11.15` writes `lst_11_15.py`. Then `from lst_11_15 import StreamRetriever`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-11-15) and [December 23, 2026](../CHANGELOG.md#entry-11-13).
- **File:** [chapters/ch11/lst-11.15.py](../chapters/ch11/lst-11.15.py) (chapter 11)

## Also good to know

- Nothing removes duplicates, whatever the comment says: a batch and the events that it sums up can both take a place in `top_k`.
