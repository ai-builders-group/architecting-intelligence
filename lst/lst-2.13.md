# SQL and refund output guardrails (lst-2.13)

Checks SQL with the database compiler and refund decisions against the amount due and the confidence floor, retrying only format errors.

## Known problems

- **2.13** lets every `SELECT` pass, for every table and every customer: `sql_guardrail` only checks that the SQL reads. Run the SQL that passes with a database role that sees only the rows of the signed-in customer.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-2.12](lst-2.12.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - `schema_only.db` in the folder where your program runs: a SQLite file with your tables but without data. If the file is missing, `sql_guardrail` raises an error; if a table is missing in it, every query on that table is refused.
  - `get_order_details` and `calculate_refund_amount`: both raise until you write them.
  - In `get_order_details`, a check that the order belongs to the signed-in customer and to this request: the model chooses the `order_id`.
- **Use it in your code:** `python tools/get_listing.py lst-2.13` writes `lst_2_13.py`. Then `from lst_2_13 import handle_refund, sql_guardrail`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-2-10).
- **File:** [chapters/ch02/lst-2.13.py](../chapters/ch02/lst-2.13.py) (chapter 2)

## Also good to know

- `dispatch_refund` never reads `max_retries` or `timeout_seconds`: it always allows three calls and never stops a hanging one. Set a timeout in `generate`.
