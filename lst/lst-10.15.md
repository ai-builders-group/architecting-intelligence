# Hybrid retrieval with reciprocal rank fusion (lst-10.15)

Combines vector and full-text searches filtered by tenant and the caller's groups (both required) with independent timeouts, score thresholds, and reciprocal rank fusion. Raises, or falls back to text matches, until you supply an embedding function.

- **Chapter:** 10
- **Class:** Needs service postgresql-pgvector and earlier listing lst-10.14
- **Needs:** Python 3.12+; `asyncpg` (`pip install -r requirements/postgres.txt`); PostgreSQL with pgvector (see [SERVICES](../docs/SERVICES.md)); the definitions from [lst-10.14](lst-10.14.md); your embedding model
- **File:** [chapters/ch10/lst-10.15.py](../chapters/ch10/lst-10.15.py)
