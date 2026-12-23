# Execution bound to approved proposals (lst-7.9)

Outlines approval checks that preserve state on rejection, verify proposal hashes, and require the store to compare the approved version and write atomically per step. Implement `execute_if_current` in the store and raise `StateConflict` on a mismatch. Earlier steps stand.

## Known problems

- **7.8** doesn't show the steps, but **7.9** runs them: the reviewer approves tool calls that they never saw. Show the tool and the arguments of each step too.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.6](lst-7.6.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - `generate_proposal`, `ask_human_sync`, `audit_log`, `logger` and your own `AgentState`.
  - `execute_if_current`: it must compare the version and write in one step, or it can overwrite a change made since the approval.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-6).
- **File:** [chapters/ch07/lst-7.9.py](../chapters/ch07/lst-7.9.py) (chapter 7)

## Also good to know

- The 60 seconds are an example. Set a deadline that your reviewers can meet: a timeout changes nothing, just like a rejection.
