# Recent and historical event retrieval (lst-11.15)

Retrieves recent events and archived batches concurrently, blends cosine similarity on one [0, 1] scale with temporal decay, and returns the highest-scoring results.

- **Chapter:** 11
- **Class:** Needs service postgresql-pgvector and earlier listing lst-11.13
- **Needs:** Python 3.12+; `asyncpg`, `numpy` (`pip install -r requirements/postgres.txt`); `faiss-cpu` (`pip install -r requirements/services.txt`); PostgreSQL with pgvector (see [SERVICES](../docs/SERVICES.md)); the definitions from [lst-11.12](lst-11.12.md) and [lst-11.13](lst-11.13.md)
- **File:** [chapters/ch11/lst-11.15.py](../chapters/ch11/lst-11.15.py)
