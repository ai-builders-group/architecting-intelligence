# Merkle tree document delta detection (lst-9.25)

Compares stored section hashes with new chunks and returns processing, preservation, and deletion groups while updating the stored tree.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with PostgreSQL.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg` and `pydantic`).
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **You add:** The `document_merkle_tree` table: no file here creates it.
- **Import it:** save the code in your project as `lst_9_25.py`, then `from lst_9_25 import MerkleDeltaDetector`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.25.py](../chapters/ch09/lst-9.25.py) (chapter 9)
