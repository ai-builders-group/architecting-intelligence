# Bounded tool execution with correction (lst-1.12)

Retries transient tool errors within a capped attempt budget, records correction steps, and returns success, aborted, or failed-safe status.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** The real tool call: the one here is mocked.
- **Check that it loads:** `python chapters/ch01/lst-1.12.py`
- **Import it:** save the code in your project as `lst_1_12.py`, then `from lst_1_12 import L4Agent, Task`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch01/lst-1.12.py](../chapters/ch01/lst-1.12.py) (chapter 1)
