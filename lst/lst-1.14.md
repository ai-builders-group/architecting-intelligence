# Session-bound tool allowlist sketch (lst-1.14)

Outlines allowlisted tool execution that rejects caller-supplied identity fields and supplies tenant and customer identity from the session.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - `read_order_from_db`, `issue_refund_with_limits` and `send_templated_email`.
  - The $50 limit inside your `issue_refund_with_limits`: here it stands only in the tool's description.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-1-11).
- **File:** [chapters/ch01/lst-1.14.py](../chapters/ch01/lst-1.14.py) (chapter 1)
