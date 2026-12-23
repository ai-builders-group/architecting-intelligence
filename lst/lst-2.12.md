# Refund output contract with a cap (lst-2.12)

Defines the refund decision schema and raises a manager handoff when an approval exceeds the single automatic refund limit.

## Use it

- **On its own:** Yes. It prints one line: an approval over the limit raises `NeedsManager`.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Run:** `python chapters/ch02/lst-2.12.py`
- **Import it:** save the code in your project as `lst_2_12.py`, then `from lst_2_12 import RefundDecision, NeedsManager`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch02/lst-2.12.py](../chapters/ch02/lst-2.12.py) (chapter 2)
