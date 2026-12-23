# Refund validation and escalation (lst-1.11)

Validates refund parameters and checks tool permissions, confidence, refund limits, and a stub policy before returning an action or escalation.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** The model and the policy: the confidence is a fixed number, and the policy is a stub.
- **Check that it loads:** `python chapters/ch01/lst-1.11.py`
- **Import it:** save the code in your project as `lst_1_11.py`, then `from lst_1_11 import L3Agent, RefundAction`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch01/lst-1.11.py](../chapters/ch01/lst-1.11.py) (chapter 1)
