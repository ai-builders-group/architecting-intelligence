# Confidence based escalation policy (lst-7.1)

Routes proposals to human review when validation, entropy, tool ambiguity, or novelty signals exceed policy limits.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch07/lst-7.1.py`
- **Import it:** save the code in your project as `lst_7_1.py`, then `from lst_7_1 import should_escalate, EscalationPolicy`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.1.py](../chapters/ch07/lst-7.1.py) (chapter 7)
