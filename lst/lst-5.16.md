# Agent state with execution history (lst-5.16)

Defines serializable agent state with provenance, node execution records, resource counters, and methods to append, retrieve, and prune history.

## Known problems

- **5.16**: don't use the history to decide whether a step has already run. `prune_history` deletes old entries, and then the step looks as if it never ran. Keep idempotency keys of your own.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch05/lst-5.16.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-5.16` writes `lst_5_16.py`. Then `from lst_5_16 import AgentState, NodeExecution`.
- **File:** [chapters/ch05/lst-5.16.py](../chapters/ch05/lst-5.16.py) (chapter 5)
