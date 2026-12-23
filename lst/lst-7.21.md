# Asynchronous approval and workflow resumption (lst-7.21)

Outlines checkpoint creation, review notifications, caller authorization, and duplicate handling for a workflow resume endpoint.

## Known problems

- **7.21** makes a new checkpoint and a new link on every call of `ask_human`. If your run is retried, the same action can be approved twice and then runs twice. Note with the run that you have asked, and don't ask again when it's repeated.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.20](lst-7.20.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `asyncpg`, `fastapi`, `pydantic` and `pydantic_core`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:**
  - `checkpoint_manager`, the `CheckpointManager` for the endpoint: the file uses it but never creates it.
  - A `notification_service` with an async `send_email`, and `_get_approver_email`: it's empty, so the mail has no address, without an error.
  - Your own address in `approval_url`, and a review page behind it: the one here is made up, and the mail goes out with it, without an error.
  - `get_current_user` and `caller_owns_run`: they are empty, so every answer is refused.
  - Your own `AgentState`, with the three fields here and all of yours: this one drops every other field of `state_snapshot`, such as an amount or an order, without an error.
  - A check that the resumed run does exactly what `proposal` showed the person: nothing here ties it to `state_snapshot`.
  - The line in `resume_workflow` that resumes your graph: until you write it, the decision is recorded but nothing goes on, without an error. The LangGraph line in the comment lacks the `thread_id`, so it doesn't find the paused run.
  - An action that is safe to run twice. If the resume takes longer than five minutes or fails, a second click starts it again; without a second click, a failed resume is never repeated.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-20).
- **File:** [chapters/ch07/lst-7.21.py](../chapters/ch07/lst-7.21.py) (chapter 7)

## Also good to know

- The reviewer's `feedback` isn't stored. Save it before the request ends, or pass it to your graph.
