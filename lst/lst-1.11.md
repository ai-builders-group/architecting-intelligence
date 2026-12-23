# Refund validation and escalation (lst-1.11)

Validates refund parameters and checks tool permissions, confidence, refund limits, and a stub policy before returning an action or escalation.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - The model and the policy: the confidence is a fixed number, and the policy is a stub.
  - What the order can still refund, from your own order data, as `refundable_remaining`.
- **Check that it loads:** `python chapters/ch01/lst-1.11.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-1.11` writes `lst_1_11.py`. Then `from lst_1_11 import L3Agent, RefundAction`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-1-11).
- **File:** [chapters/ch01/lst-1.11.py](../chapters/ch01/lst-1.11.py) (chapter 1)
