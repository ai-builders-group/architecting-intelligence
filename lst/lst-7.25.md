# Verification routed through human oversight (lst-7.25)

Combines verifier consensus, circuit breaker routing, load shedding, autonomous tool execution, and asynchronous human approval requests.

## Use it

- **On its own:** No. Put the code of [lst-7.1](lst-7.1.md), [lst-7.20](lst-7.20.md), [lst-7.21](lst-7.21.md), [lst-7.24](lst-7.24.md) and [lst-7.26](lst-7.26.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([setup notes](../docs/SERVICES.md)).
- **You add:** `_verify_single` in [lst-7.24](lst-7.24.md), and an `AgentState` that also has `audit_log` and `tools`.
- **Import it:** save the code in your project as `lst_7_25.py`, then `from lst_7_25 import ExceptionHandlerSupervisor`. Keep `from __future__ import annotations` as its first line.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.25.py](../chapters/ch07/lst-7.25.py) (chapter 7)
