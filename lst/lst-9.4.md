# Table arithmetic verification and escalation (lst-9.4)

Checks table totals, requests correction for discrepancies, and escalates extraction when verification fails or the cascade used a tiebreaker.

## Known problems

- **9.3 and 9.4** can accept a table that contains a wrong figure (for example, in a row that doesn't add up when no column heading contains "Total", or a total that is off by less than 1%), or that lacks a cell only one model read. They read only the first table on a page. They don't accept a correct table that has a subtotal row or no totals row: 9.3 marks it `escalated`, and 9.4 raises `HumanEscalationRequired`.
- Don't use 9.3 and 9.4 on real invoices or other financial documents without your own checks.

## Use it

- **On its own:** No. Put the code of [lst-9.2](lst-9.2.md) and [lst-9.3](lst-9.3.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pydantic` and `scipy`).
- **Import it:** save the code in your project as `lst_9_4.py`, then `from lst_9_4 import extract_with_verification, TableVerifier`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.4.py](../chapters/ch09/lst-9.4.py) (chapter 9)
