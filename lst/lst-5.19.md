# PostgreSQL checkpointer with optimistic locking (lst-5.19)

Saves and loads serialized agent state, checks expected versions for concurrent updates, and lists checkpoints awaiting human review.

## Known problems

- **5.19** has no tenant filter: `list_pending_human_reviews` returns the rows of every tenant, and `load` takes any `execution_id`. Add a tenant column, fill it in `save`, and filter both by the signed-in tenant.
- **5.19** needs a PostgreSQL driver that `requirements/postgres.txt` doesn't install: `psycopg[binary]` with SQLAlchemy 2.1 or newer, `psycopg2-binary` with 2.0.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with PostgreSQL.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt "psycopg[binary]"` (it needs `pydantic`, `sqlalchemy` and `psycopg[binary]`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:**
  - The `checkpoints` table: [lst-5.18](lst-5.18.md) creates it.
  - The address of your database, in the form `postgresql://user:password@host:5432/name`.
  - The version: pass what `load` returns to `save` as `expected_version`.
- **Use it in your code:** `python tools/get_listing.py lst-5.19` writes `lst_5_19.py`. Then `from lst_5_19 import PostgresCheckpointer, AgentState`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-5-18).
- **File:** [chapters/ch05/lst-5.19.py](../chapters/ch05/lst-5.19.py) (chapter 5)
