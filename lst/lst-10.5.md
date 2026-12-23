# Corrective retrieval filtering pipeline (lst-10.5)

Grades retrieved parent documents, filters by relevance and confidence, and raises an error when none remain.

## Known problems

- **9.41, 10.3, 10.5 and 10.15** need an `acl_groups text[]` column in `child_chunks`, and all but 10.15 also in `parent_documents`. Until you fill it, every search comes back empty. If everyone in a tenant may read everything, give every row one shared group and pass that.

## Use it

- **On its own:** No. Put the code of [lst-10.1](lst-10.1.md), [lst-10.3](lst-10.3.md) and [lst-10.4](lst-10.4.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg` and `pydantic`).
- **Service:** PostgreSQL with pgvector ([setup notes](../docs/SERVICES.md)).
- **You add:** `_embed` in [lst-10.3](lst-10.3.md) and `_ask_grader` in [lst-10.4](lst-10.4.md).
- **Import it:** save the code in your project as `lst_10_5.py`, then `from lst_10_5 import corrective_rag_pipeline`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch10/lst-10.5.py](../chapters/ch10/lst-10.5.py) (chapter 10)
