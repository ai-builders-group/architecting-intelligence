# State reducers for graph updates (lst-5.17)

Applies state deltas through append or overwrite reducers, copies state before changes, and rejects overwrites of metadata and history.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch05/lst-5.17.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-5.17` writes `lst_5_17.py`. Then `from lst_5_17 import apply_delta, AgentState`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-5-17).
- **File:** [chapters/ch05/lst-5.17.py](../chapters/ch05/lst-5.17.py) (chapter 5)
