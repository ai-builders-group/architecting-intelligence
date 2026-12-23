# Post hoc human audit sampling (lst-7.27)

Executes tools immediately and samples results for later review, increasing sampling probability for low confidence decisions.

## Use it

- **On its own:** No. Put the code of [lst-7.20](lst-7.20.md) and [lst-7.21](lst-7.21.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **You add:** An `AgentState` that also has `tools`, and a real queue for the audits: here it's a list in memory.
- **Import it:** save the code in your project as `lst_7_27.py`, then `from lst_7_27 import SilentAuditorSupervisor`. Keep `from __future__ import annotations` as its first line.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.27.py](../chapters/ch07/lst-7.27.py) (chapter 7)
