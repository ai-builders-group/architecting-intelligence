# Synchronous approval with asynchronous fallback (lst-7.22)

Outlines a human tool that switches to asynchronous approval when the synchronous request returns no response.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.20](lst-7.20.md) and [lst-7.21](lst-7.21.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **You add:** `SyncHumanTool`.
- **File:** [chapters/ch07/lst-7.22.py](../chapters/ch07/lst-7.22.py) (chapter 7)
