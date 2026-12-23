# Agent contract interface (lst-2.5)

Defines an abstract agent contract for input schemas, readable context, callable tools, output guardrails, and exit criteria.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** A subclass of `AgenticContract` for your agent.
- **Check that it loads:** `python chapters/ch02/lst-2.5.py`
- **Import it:** save the code in your project as `lst_2_5.py`, then `from lst_2_5 import AgenticContract, Tool`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch02/lst-2.5.py](../chapters/ch02/lst-2.5.py) (chapter 2)
