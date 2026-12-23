# Typed MCP metrics tool (lst-17.9)

Exposes a local fixture metrics tool with bounded UTC requests, source-specific metric semantics, and request-bound output validation.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/mcp.txt` (it needs `mcp` and `pydantic`).
- **Check that it loads:** `python chapters/ch17/lst-17.9.txt` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-17.9` writes `lst_17_9.py`. Then `from lst_17_9 import fetch_metrics`.
- **File:** [chapters/ch17/lst-17.9.txt](../chapters/ch17/lst-17.9.txt) (chapter 17)

## Also good to know

- The answer doesn't say what its `error_rate` counts: failed requests per completed request in the primary source, server errors per accepted request in the secondary one. Don't compare the two.
