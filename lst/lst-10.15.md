# Hybrid retrieval with reciprocal rank fusion (lst-10.15)

Combines vector and full-text searches filtered by tenant and the caller's groups (both required) with independent timeouts, score thresholds, and reciprocal rank fusion. Raises, or falls back to text matches, until you supply an embedding function.

## Known problems

- **9.41, 10.3, 10.5 and 10.15** need an `acl_groups text[]` column in `child_chunks`, and all but 10.15 also in `parent_documents`. Until you fill it, every search comes back empty. **10.15** also looks for the tenant under `tenant_id` in the `metadata` of each chunk, not in the column that 10.3 uses: without it, its list is empty too. If everyone in a tenant may read everything, give every row one shared group and pass that.
- **10.15**, with fallback on: the results are marked `is_partial` if one of the two searches fails. The list is empty, without any mark, if both fail or if one fails and the other finds nothing.
- **10.3 and 10.15** need your own `_embed`, with the model that built your index. Until you write it, 10.3 raises `NotImplementedError`. So does 10.15 with fallback off; with fallback on, you get text matches only, marked `is_partial`.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-10.14](lst-10.14.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg` and `pydantic`).
- **Service:** PostgreSQL with pgvector ([all services](../docs/SERVICES.md)).
- **You add:**
  - `_embed`, which raises until you write it.
  - The `child_chunks` table: no file here creates it.
  - Tenant and `acl_groups` from the signed-in session, never from the request.
- **Use it in your code:** `python tools/get_listing.py lst-10.15` writes `lst_10_15.py`. Then `from lst_10_15 import HybridRetriever`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-10-3).
- **File:** [chapters/ch10/lst-10.15.py](../chapters/ch10/lst-10.15.py) (chapter 10)

## Also good to know

- `dense_min_score` is 0.7. With the `text-embedding-3` models, good matches can score lower, and then they're missing without a mark. Measure your scores first, or set `enable_score_gating=False`.
- The text search needs every word of the question in one chunk, except very common ones. Long questions can find nothing: pass keywords, or change the query.
- `dense_timeout_ms` also covers your call of `_embed`. Raise it if that takes a few hundred milliseconds.
