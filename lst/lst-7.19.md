# Signed human decision webhook (lst-7.19)

Outlines a FastAPI endpoint that checks webhook signatures, run ownership, and the decision itself before storing it and requesting resumption.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `fastapi` and `pydantic`).
- **You add:** `WEBHOOK_SECRET` in your environment before the file loads, and `get_storage`, `get_human_tool`, `get_caller_id` and `load_owner`: all four raise until you write them.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-14).
- **File:** [chapters/ch07/lst-7.19.py](../chapters/ch07/lst-7.19.py) (chapter 7)
