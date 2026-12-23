# Signed human decision webhook (lst-7.19)

Outlines a FastAPI endpoint that checks webhook signatures, run ownership, and the decision itself before storing it and requesting resumption.

## Known problems

- **7.19** answers every click with `ok`, but only the first decision counts. Somebody who rejects too late believes that the action was stopped. Read the stored decision back, and show the person which one applies.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `fastapi` and `pydantic`).
- **You add:**
  - `WEBHOOK_SECRET` in your environment before the file loads.
  - `get_storage`, `get_human_tool`, `get_caller_id` and `load_owner`: all four raise until you write them.
  - The end of `resume_run`, which hands the run back to your graph: until you write it, the decision is stored but nothing goes on, without an error.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-14).
- **File:** [chapters/ch07/lst-7.19.py](../chapters/ch07/lst-7.19.py) (chapter 7)

## Also good to know

- The stored decision names no person and no time: `decided_at` is set when it's read back. Store `caller_id` and the time yourself.
