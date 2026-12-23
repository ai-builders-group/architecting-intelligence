# Refund output contract with a cap (lst-2.12)

Defines the refund decision schema and raises a manager handoff when an approval exceeds the single automatic refund limit.

## Known problems

- **2.12** approves up to 100 without a person. The limit has no currency, and it applies to each decision: two refunds for one order aren't added up. Set `REFUND_AUTO_LIMIT` to your own amount, and check the currency and the total yourself.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes. It prints one line: an approval over the limit raises `NeedsManager`.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Run:** `python chapters/ch02/lst-2.12.py`
- **Use it in your code:** `python tools/get_listing.py lst-2.12` writes `lst_2_12.py`. Then `from lst_2_12 import RefundDecision, NeedsManager`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-2-10).
- **File:** [chapters/ch02/lst-2.12.py](../chapters/ch02/lst-2.12.py) (chapter 2)
