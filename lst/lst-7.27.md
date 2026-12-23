# Post hoc human audit sampling (lst-7.27)

Executes tools immediately and samples results for later review, increasing sampling probability for low confidence decisions.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-7.20](lst-7.20.md) and [lst-7.21](lst-7.21.md) above it, in this order, in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:**
  - Everything that [lst-7.21](lst-7.21.md) leaves to you.
  - An `AgentState` that also has `tools`.
  - A real queue for the audits: here it's a list in memory. Wait for `_audit_tasks` before the process ends, or samples get lost.
- **Use it in your code:** `python tools/get_listing.py lst-7.27` writes `lst_7_27.py`. Then `from lst_7_27 import SilentAuditorSupervisor`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-27).
- **File:** [chapters/ch07/lst-7.27.py](../chapters/ch07/lst-7.27.py) (chapter 7)
