# Agent contract interface (lst-2.5)

Defines an abstract agent contract for input schemas, readable context, callable tools, output guardrails, and exit criteria.

## Known problems

- **2.5** only declares its limits. Nothing here enforces `context_scope`, `tools` or `guardrails`, whatever the docstrings say: your own dispatcher has to.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** A subclass of `AgenticContract` for your agent.
- **Check that it loads:** `python chapters/ch02/lst-2.5.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-2.5` writes `lst_2_5.py`. Then `from lst_2_5 import AgenticContract, Tool`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-2-5).
- **File:** [chapters/ch02/lst-2.5.py](../chapters/ch02/lst-2.5.py) (chapter 2)
