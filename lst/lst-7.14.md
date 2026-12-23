# Interruptible human approval tool (lst-7.14)

Requests approval once, suspends pending workflows, validates returned decisions, and rejects proposals when the review deadline expires.

## Use it

- **On its own:** No. Put the code of [lst-7.13](lst-7.13.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** A storage such as the one in [lst-7.15](lst-7.15.md), and a notifier such as the one in [lst-7.17](lst-7.17.md) or [lst-7.18](lst-7.18.md).
- **Import it:** save the code in your project as `lst_7_14.py`, then `from lst_7_14 import HumanTool, HumanInterruptSignal`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.14.py](../chapters/ch07/lst-7.14.py) (chapter 7)
