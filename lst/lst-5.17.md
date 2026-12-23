# State reducers for graph updates (lst-5.17)

Applies state deltas through append or overwrite reducers, copies state before changes, and rejects overwrites of metadata and history.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch05/lst-5.17.py`
- **Import it:** save the code in your project as `lst_5_17.py`, then `from lst_5_17 import apply_delta, AgentState`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch05/lst-5.17.py](../chapters/ch05/lst-5.17.py) (chapter 5)
