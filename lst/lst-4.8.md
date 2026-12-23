# Retry and escalation loop sketch (lst-4.8)

Outlines tier escalation with validation, transient retries, backoff, failure context, provider-error handling, and a terminal exit for safety refusals. The commit method raises until you write it.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **You add:**
  - The modules `clients`, `schemas` and `telemetry` that it imports. They aren't in this repository.
  - `commit_effects`, which raises until you write it. After a `CommitFailed`, repeat only the commit, with its `output` and the same `intent_key`: repeating the request can commit a second output.
  - A validator that returns `FailureType.SAFETY_REFUSAL` when the model refuses.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-8).
- **File:** [chapters/ch04/lst-4.8.txt](../chapters/ch04/lst-4.8.txt) (chapter 4)
