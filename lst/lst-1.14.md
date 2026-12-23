# Session-bound tool allowlist sketch (lst-1.14)

Outlines allowlisted tool execution that rejects caller-supplied identity fields and supplies tenant and customer identity from the session.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `read_order_from_db`, `issue_refund_with_limits` and `send_templated_email`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch01/lst-1.14.py](../chapters/ch01/lst-1.14.py) (chapter 1)
