# Cascaded table extraction consensus (lst-9.3)

Aligns extracted cells spatially, keeps one model's reading per cell or empties the cell, and requests another model when alignment, verification, or confidence gates fail.

## Known problems

- **9.3 and 9.4** can accept a table that contains a wrong figure (for example, in a row that doesn't add up when no column heading contains "Total", or a total that is off by less than 1%), or that lacks a cell only one model read. They read only the first table on a page. They don't accept a correct table that has a subtotal row or no totals row: 9.3 marks it `escalated`, and 9.4 raises `HumanEscalationRequired`.
- Don't use 9.3 and 9.4 on real invoices or other financial documents without your own checks.
- **9.3** drops a cell from the `escalated` table if the tiebreaker missed it, even if the first two readings agree. Let the reviewer compare it with the page itself.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.2](lst-9.2.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy`, `pydantic` and `scipy`).
- **You add:** `TableVerifier` from [lst-9.4](lst-9.4.md). The file you get for that listing holds this one too.
- **Use it in your code:** `python tools/get_listing.py lst-9.3` writes `lst_9_3.py`. Then `from lst_9_3 import ConsensusExtractor`.
- **File:** [chapters/ch09/lst-9.3.py](../chapters/ch09/lst-9.3.py) (chapter 9)
