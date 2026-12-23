# Hybrid retrieval with reciprocal rank fusion (lst-10.15)

Combines vector and full-text searches filtered by tenant and the caller's groups (both required) with independent timeouts, score thresholds, and reciprocal rank fusion. Raises, or falls back to text matches, until you supply an embedding function.

## Known problems

- **10.15**, with fallback on: the results are marked `is_partial` if one of the two searches fails. The list is empty, without any mark, if both fail or if one fails and the other finds nothing.
- **9.41, 10.3, 10.5 and 10.15** need an `acl_groups text[]` column in `child_chunks`, and all but 10.15 also in `parent_documents`. Until you fill it, every search comes back empty. If everyone in a tenant may read everything, give every row one shared group and pass that.
- **10.3 and 10.15** need your own `_embed`, with the model that built your index. Until you write it, 10.3 raises `NotImplementedError`. So does 10.15 with fallback off; with fallback on, you get text matches only, marked `is_partial`.

## Use it

- **On its own:** No. Put the code of [lst-10.14](lst-10.14.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg` and `pydantic`).
- **Service:** PostgreSQL with pgvector ([setup notes](../docs/SERVICES.md)).
- **You add:** `_embed`, which raises until you write it, and the `child_chunks` table: no file here creates it.
- **Import it:** save the code in your project as `lst_10_15.py`, then `from lst_10_15 import HybridRetriever`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch10/lst-10.15.py](../chapters/ch10/lst-10.15.py) (chapter 10)
