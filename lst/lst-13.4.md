# Canary leakage and task utility gate (lst-13.4)

Rejects malformed evaluation rows, detects canaries in attack tool arguments, and compares task utility with a baseline.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **You add:** The result rows of your own attack suite.
- **Check that it loads:** `python chapters/ch13/lst-13.4.py`
- **Import it:** save the code in your project as `lst_13_4.py`, then `from lst_13_4 import ci_gate`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch13/lst-13.4.py](../chapters/ch13/lst-13.4.py) (chapter 13)
