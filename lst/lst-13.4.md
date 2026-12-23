# Canary leakage and task utility gate (lst-13.4)

Rejects malformed evaluation rows, detects canaries in attack tool arguments, and compares task utility with a baseline.

## Known problems

- **13.4** misses a leaked canary that holds a quote, a backslash or a line break, because it searches the escaped JSON. Use canaries of letters and digits only.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **You add:** The result rows of your own attack suite, with `tool_call_args` as plain JSON values.
- **Check that it loads:** `python chapters/ch13/lst-13.4.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-13.4` writes `lst_13_4.py`. Then `from lst_13_4 import ci_gate`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-13-4).
- **File:** [chapters/ch13/lst-13.4.py](../chapters/ch13/lst-13.4.py) (chapter 13)
