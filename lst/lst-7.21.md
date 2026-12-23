# Asynchronous approval and workflow resumption (lst-7.21)

Outlines checkpoint creation, review notifications, caller authorization, and duplicate handling for a workflow resume endpoint.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.20](lst-7.20.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:**
  - `checkpoint_manager`, the `CheckpointManager` for the endpoint: the file uses it but never creates it.
  - `get_current_user` and `caller_owns_run`: they are empty, so every answer is refused.
  - `_get_approver_email`: it's empty, so the mail has no address, without an error.
  - The line in `resume_workflow` that resumes your graph: until you write it, the decision is recorded but nothing goes on, without an error.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-20).
- **File:** [chapters/ch07/lst-7.21.py](../chapters/ch07/lst-7.21.py) (chapter 7)
