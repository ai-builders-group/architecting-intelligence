# Reasoning budgets and trace schemas (lst-3.13)

Defines validated reasoning budgets, verifier results, trace nodes, and execution results for chain-of-thought, tree-of-thoughts, and best-of-N strategies.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `httpx` and `pydantic`).
- **Check that it loads:** `python chapters/ch03/lst-3.13.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-3.13` writes `lst_3_13.py`. Then `from lst_3_13 import ReasoningBudget, ReasoningTrace`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-3-13).
- **File:** [chapters/ch03/lst-3.13.py](../chapters/ch03/lst-3.13.py) (chapter 3)
