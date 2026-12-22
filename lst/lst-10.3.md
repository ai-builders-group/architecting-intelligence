# Dense retrieval with parent expansion (lst-10.3)

Queries vectors by tenant and the caller's groups (both required) with optional metadata filters, and expands matching chunks into parent documents, best match first. Raises until you supply an embedding function.

- **Chapter:** 10
- **Class:** Needs service postgresql-pgvector and earlier listing lst-10.1
- **Needs:** Python 3.12+; `asyncpg` (`pip install -r requirements/postgres.txt`); PostgreSQL with pgvector (see [SERVICES](../docs/SERVICES.md)); the definitions from [lst-10.1](lst-10.1.md); your embedding model
- **File:** [chapters/ch10/lst-10.3.py](../chapters/ch10/lst-10.3.py)
