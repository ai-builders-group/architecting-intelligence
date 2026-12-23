# Approval before each action (lst-7.23)

Saves the current state through an asynchronous human tool and requests approval for an action plan.

## Known problems

- **7.23 and 7.25** don't store the action: the checkpoint holds only the state. After the approval, nothing knows what to run, and no error says so. Store the action with the run.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-7.20](lst-7.20.md) and [lst-7.21](lst-7.21.md) above it, in this order, in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:** Everything that [lst-7.21](lst-7.21.md) leaves to you.
- **Use it in your code:** `python tools/get_listing.py lst-7.23` writes `lst_7_23.py`. Then `from lst_7_23 import CoPilotSupervisor`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-23).
- **File:** [chapters/ch07/lst-7.23.py](../chapters/ch07/lst-7.23.py) (chapter 7)

## Also good to know

- `None` means only that the request was sent, not that it was rejected, whatever the docstring says.
