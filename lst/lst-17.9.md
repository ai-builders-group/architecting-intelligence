# Typed MCP metrics tool (lst-17.9)

Exposes a local fixture metrics tool with bounded UTC requests, source-specific metric semantics, and request-bound output validation.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/mcp.txt` (it needs `mcp` and `pydantic`).
- **Check that it loads:** `python chapters/ch17/lst-17.9.txt`
- **Import it:** save the code in your project as `lst_17_9.py`, then `from lst_17_9 import fetch_metrics`.
- **File:** [chapters/ch17/lst-17.9.txt](../chapters/ch17/lst-17.9.txt) (chapter 17)
