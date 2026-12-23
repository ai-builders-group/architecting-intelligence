# Asynchronous approval and workflow resumption (lst-7.21)

Outlines checkpoint creation, review notifications, caller authorization, and duplicate handling for a workflow resume endpoint.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.20](lst-7.20.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **You add:** `get_current_user`, `caller_owns_run` and `_get_approver_email`: they are empty here.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.21.py](../chapters/ch07/lst-7.21.py) (chapter 7)
