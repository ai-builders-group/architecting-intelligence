# PostgreSQL checkpoints with resume tokens (lst-7.20)

Persists workflow snapshots, verifies signed resume tokens, claims resumptions, records results, and removes expired checkpoints.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with PostgreSQL.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **You add:** The `agent_checkpoints` table: no file here creates it.
- **Import it:** save the code in your project as `lst_7_20.py`, then `from lst_7_20 import CheckpointManager`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.20.py](../chapters/ch07/lst-7.20.py) (chapter 7)
