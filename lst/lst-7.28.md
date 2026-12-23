# Coalesced approval for uncertain steps (lst-7.28)

Outlines staging a plan, batching uncertain steps for review, and committing only after approval or when no escalation is needed.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.1](lst-7.1.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `plan_step`, `build_proposal`, `ask_human` and `commit_steps`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-6).
- **File:** [chapters/ch07/lst-7.28.py](../chapters/ch07/lst-7.28.py) (chapter 7)
