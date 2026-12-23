# Dense retrieval with parent expansion (lst-10.3)

Queries vectors by tenant and the caller's groups (both required) with optional metadata filters, and expands matching chunks into parent documents, best match first. Raises until you supply an embedding function.

## Known problems

- **9.41, 10.3, 10.5 and 10.15** need an `acl_groups text[]` column in `child_chunks`, and all but 10.15 also in `parent_documents`. Until you fill it, every search comes back empty. **10.15** also looks for the tenant under `tenant_id` in the `metadata` of each chunk, not in the column that 10.3 uses: without it, its list is empty too. If everyone in a tenant may read everything, give every row one shared group and pass that.
- **10.3 and 10.15** need your own `_embed`, with the model that built your index. Until you write it, 10.3 raises `NotImplementedError`. So does 10.15 with fallback off; with fallback on, you get text matches only, marked `is_partial`.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-10.1](lst-10.1.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg` and `pydantic`).
- **Service:** PostgreSQL with pgvector ([all services](../docs/SERVICES.md)).
- **You add:**
  - `_embed`, which raises until you write it.
  - The tables `child_chunks` and `parent_documents`: no file here creates them.
  - Tenant and `acl_groups` from the signed-in session, never from the request.
  - Groups for each parent document: only those that may read all of it.
- **Use it in your code:** `python tools/get_listing.py lst-10.3` writes `lst_10_3.py`. Then `from lst_10_3 import DenseRetriever`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-10-3).
- **File:** [chapters/ch10/lst-10.3.py](../chapters/ch10/lst-10.3.py) (chapter 10)

## Also good to know

- With an HNSW or IVFFlat index, `pgvector` filters only after the index search, so a small tenant can get few rows or none. Test with your smallest tenant. From version 0.8, `pgvector` offers iterative scans for this.
