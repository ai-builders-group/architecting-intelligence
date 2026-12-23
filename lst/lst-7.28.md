# Coalesced approval for uncertain steps (lst-7.28)

Outlines staging a plan, batching uncertain steps for review, and committing only after approval or when no escalation is needed.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.1](lst-7.1.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - `plan_step` and `ask_human`.
  - `build_proposal`, whose `content_hash` covers the whole plan.
  - `commit_steps`, which must check `required_hash` against the exact plan, and every precondition, before it writes anything.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-6).
- **File:** [chapters/ch07/lst-7.28.py](../chapters/ch07/lst-7.28.py) (chapter 7)
