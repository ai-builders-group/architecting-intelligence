# PostgreSQL checkpointer with optimistic locking (lst-5.19)

Saves and loads serialized agent state, checks expected versions for concurrent updates, and lists checkpoints awaiting human review.

## Known problems

- **5.19** needs a PostgreSQL driver that `requirements/postgres.txt` doesn't install: `psycopg[binary]` with SQLAlchemy 2.1 or newer, `psycopg2-binary` with 2.0.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with PostgreSQL.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `pydantic` and `sqlalchemy`).
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **You add:** The `checkpoints` table: [lst-5.18](lst-5.18.md) creates it.
- **Import it:** save the code in your project as `lst_5_19.py`, then `from lst_5_19 import PostgresCheckpointer, AgentState`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch05/lst-5.19.py](../chapters/ch05/lst-5.19.py) (chapter 5)
