# SQL and refund output guardrails (lst-2.13)

Checks SQL with the database compiler and refund decisions against the amount due and the confidence floor, retrying only format errors.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-2.12](lst-2.12.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - `get_order_details` and `calculate_refund_amount`: both raise until you write them.
  - In `get_order_details`, a check that the order belongs to the signed-in customer and to this request: the model chooses the `order_id`.
- **Use it in your code:** `python tools/get_listing.py lst-2.13` writes `lst_2_13.py`. Then `from lst_2_13 import handle_refund, sql_guardrail`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-2-10).
- **File:** [chapters/ch02/lst-2.13.py](../chapters/ch02/lst-2.13.py) (chapter 2)
