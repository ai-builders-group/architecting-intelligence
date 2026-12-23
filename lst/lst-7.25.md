# Verification routed through human oversight (lst-7.25)

Combines verifier consensus, circuit breaker routing, load shedding, autonomous tool execution, and asynchronous human approval requests.

## Known problems

- **7.25** decides only by the vote of the verifiers: it never reads `policy` or the confidence score. An action far below your threshold runs by itself if they agree. Ask `should_escalate` of 7.1 first, from a file of its own because both define `ConfidenceSignals`, and send what it flags to a person instead of to 7.25.
- **7.26** lets every unflagged action run by itself, in co-pilot mode too: `gate` ignores that mode, so it changes nothing in **7.25**. When `get_mode()` says `copilot`, send everything to a person yourself.
- **7.23 and 7.25** don't store the action: the checkpoint holds only the state. After the approval, nothing knows what to run, and no error says so. Store the action with the run.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-7.1](lst-7.1.md), [lst-7.20](lst-7.20.md), [lst-7.21](lst-7.21.md), [lst-7.24](lst-7.24.md) and [lst-7.26](lst-7.26.md) above it, in this order, in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:**
  - Everything that [lst-7.21](lst-7.21.md) leaves to you.
  - `_verify_single` in [lst-7.24](lst-7.24.md).
  - An `AgentState` that also has `audit_log` and `tools`, with `tenant_id` and `approver_id` filled in. Declare `tools` with `Field(default_factory=dict, exclude=True)`: otherwise the checkpoint can't be saved, and no request goes out. Fill it again after the pause.
  - The pause while a person decides: here the run only gets the status `pending_approval` back.
  - A call of `record_human_decision` for every answer and of `record_expiry` for every request that expires: without them the queue never gets shorter, and shedding never ends.
- **Use it in your code:** `python tools/get_listing.py lst-7.25` writes `lst_7_25.py`. Then `from lst_7_25 import ExceptionHandlerSupervisor`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-23).
- **File:** [chapters/ch07/lst-7.25.py](../chapters/ch07/lst-7.25.py) (chapter 7)
