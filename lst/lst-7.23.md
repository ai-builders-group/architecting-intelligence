# Approval before each action (lst-7.23)

Saves the current state through an asynchronous human tool and requests approval for an action plan.

## Use it

- **On its own:** No. Put the code of [lst-7.20](lst-7.20.md) and [lst-7.21](lst-7.21.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **You add:** Everything that [lst-7.21](lst-7.21.md) leaves to you.
- **Import it:** save the code in your project as `lst_7_23.py`, then `from lst_7_23 import CoPilotSupervisor`. Keep `from __future__ import annotations` as its first line.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.23.py](../chapters/ch07/lst-7.23.py) (chapter 7)
