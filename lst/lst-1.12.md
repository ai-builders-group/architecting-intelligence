# Bounded tool execution with correction (lst-1.12)

Retries transient tool errors within a capped attempt budget, records correction steps, and returns success, aborted, or failed-safe status.

## Known problems

- **1.12** repeats a call that timed out, although it may already have taken effect. Give each call an idempotency key, or retry only tools that are safe to run twice.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** The real tool call: the one here is mocked.
- **Check that it loads:** `python chapters/ch01/lst-1.12.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-1.12` writes `lst_1_12.py`. Then `from lst_1_12 import L4Agent, Task`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-1-12).
- **File:** [chapters/ch01/lst-1.12.py](../chapters/ch01/lst-1.12.py) (chapter 1)

## Also good to know

- Errors are told apart by the name of their class: for a timeout, raise a subclass of `TransientToolError` with `Timeout` in its name, or the time limit isn't raised for the next try.
- The branch for "not found" is never reached, because no class name holds a space. It would only put the other tool's name into the parameters, not run that tool.
