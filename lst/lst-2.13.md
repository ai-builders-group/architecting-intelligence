# SQL and refund output guardrails (lst-2.13)

Checks SQL with the database compiler and refund decisions against the amount due and the confidence floor, retrying only format errors.

## Use it

- **On its own:** No. Put the code of [lst-2.12](lst-2.12.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `get_order_details` and `calculate_refund_amount`: both raise until you write them.
- **Import it:** save the code in your project as `lst_2_13.py`, then `from lst_2_13 import handle_refund, sql_guardrail`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch02/lst-2.13.py](../chapters/ch02/lst-2.13.py) (chapter 2)
