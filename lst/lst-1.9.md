# Human approval for tool calls (lst-1.9)

Models proposed tool calls and approval decisions, executing approved calls and checking modified calls for reversibility.

## Known problems

- **1.9** doesn't record that an approval was used: a second call of `execute_if_approved` runs the tool again. Store which approvals were executed, and refuse those.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - Your own safety check: the one here looks only at calls that a person changed, and passes the reversible ones. An approved call runs without it.
  - A schema in `PARAMETER_SCHEMAS` for each of your tools: a call without one is refused.
- **Check that it loads:** `python chapters/ch01/lst-1.9.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-1.9` writes `lst_1_9.py`. Then `from lst_1_9 import L1Agent, ApprovalDecision`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-1-9).
- **File:** [chapters/ch01/lst-1.9.py](../chapters/ch01/lst-1.9.py) (chapter 1)

## Also good to know

- `propose_action` always proposes the same user and address, and `_execute_tool` reports success without doing anything. Replace both.
