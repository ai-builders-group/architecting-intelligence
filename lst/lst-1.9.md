# Human approval for tool calls (lst-1.9)

Models proposed tool calls and approval decisions, executing approved calls and checking modified calls for reversibility.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Your own safety check: the one here lets only reversible calls pass.
- **Check that it loads:** `python chapters/ch01/lst-1.9.py`
- **Import it:** save the code in your project as `lst_1_9.py`, then `from lst_1_9 import L1Agent, ApprovalDecision`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch01/lst-1.9.py](../chapters/ch01/lst-1.9.py) (chapter 1)
