# PostgreSQL checkpoints with resume tokens (lst-7.20)

Persists workflow snapshots, verifies signed resume tokens, claims resumptions, records results, and removes expired checkpoints that nobody decided.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with PostgreSQL.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:**
  - The `agent_checkpoints` table: no file here creates it. Make `expires_at` a `timestamptz` column, or links expire at the wrong time.
  - An action that is safe to run twice: if no result is recorded after five minutes, `claim` lets a second click start it again.
  - Your own retention rules for decided checkpoints: they stay, and they can hold customer data.
- **Use it in your code:** `python tools/get_listing.py lst-7.20` writes `lst_7_20.py`. Then `from lst_7_20 import CheckpointManager`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-20).
- **File:** [chapters/ch07/lst-7.20.py](../chapters/ch07/lst-7.20.py) (chapter 7)

## Also good to know

- `cleanup_expired` deletes the expired, undecided rows and returns only their number. Read them first, so that you can end those runs and call `record_expiry` ([lst-7.26](lst-7.26.md)) for each.
