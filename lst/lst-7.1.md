# Confidence based escalation policy (lst-7.1)

Routes proposals to human review when validation, entropy, tool ambiguity, or novelty signals exceed policy limits.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch07/lst-7.1.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-7.1` writes `lst_7_1.py`. Then `from lst_7_1 import should_escalate, EscalationPolicy`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-1).
- **File:** [chapters/ch07/lst-7.1.py](../chapters/ch07/lst-7.1.py) (chapter 7)

## Also good to know

- Nothing reads `timeout_seconds` here. Set the deadline on `HumanTool` in [lst-7.14](lst-7.14.md).
