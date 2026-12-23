# Corrective retrieval filtering pipeline (lst-10.5)

Grades retrieved parent documents, filters by relevance and confidence, and raises an error when none remain.

## Known problems

- **9.41, 10.3, 10.5 and 10.15** need an `acl_groups text[]` column in `child_chunks`, and all but 10.15 also in `parent_documents`. Until you fill it, every search comes back empty. **10.15** also looks for the tenant under `tenant_id` in the `metadata` of each chunk, not in the column that 10.3 uses: without it, its list is empty too. If everyone in a tenant may read everything, give every row one shared group and pass that.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-10.1](lst-10.1.md), [lst-10.3](lst-10.3.md) and [lst-10.4](lst-10.4.md) above it, in this order, in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg` and `pydantic`).
- **Service:** PostgreSQL with pgvector ([all services](../docs/SERVICES.md)).
- **You add:**
  - `_embed` in [lst-10.3](lst-10.3.md) and `_ask_grader` in [lst-10.4](lst-10.4.md).
  - The tables `child_chunks` and `parent_documents`: no file here creates them.
  - Tenant and `acl_groups` from the signed-in session, never from the request.
  - Groups for each parent document: only those that may read all of it.
- **Use it in your code:** `python tools/get_listing.py lst-10.5` writes `lst_10_5.py`. Then `from lst_10_5 import corrective_rag_pipeline`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-10-4-2) and [December 23, 2026](../CHANGELOG.md#entry-10-3).
- **File:** [chapters/ch10/lst-10.5.py](../chapters/ch10/lst-10.5.py) (chapter 10)
