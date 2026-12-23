# Agent state with execution history (lst-5.16)

Defines serializable agent state with provenance, node execution records, resource counters, and methods to append, retrieve, and prune history.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch05/lst-5.16.py`
- **Import it:** save the code in your project as `lst_5_16.py`, then `from lst_5_16 import AgentState, NodeExecution`.
- **File:** [chapters/ch05/lst-5.16.py](../chapters/ch05/lst-5.16.py) (chapter 5)
