# Merkle tree document delta detection (lst-9.25)

Compares stored section hashes with new chunks and returns processing, preservation, and deletion groups with the new tree to store.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with PostgreSQL.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/postgres.txt` (it needs `asyncpg` and `pydantic`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:**
  - The `document_merkle_tree` table: no file here creates it.
  - A transaction that applies the changes and calls `_store_merkle_tree` last: `detect_delta` writes nothing.
- **Use it in your code:** `python tools/get_listing.py lst-9.25` writes `lst_9_25.py`. Then `from lst_9_25 import MerkleDeltaDetector`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-25).
- **File:** [chapters/ch09/lst-9.25.py](../chapters/ch09/lst-9.25.py) (chapter 9)

## Also good to know

- A new embedding model doesn't change the tree, so nothing is embedded again. Before you index a document with a new model, delete its chunks from the index, then its stored tree: without the tree, `detect_delta` names nothing to delete.
