# Reflection termination and escalation (lst-5.14)

Routes reflection state to output, generation, or a dead-letter branch, whose node sets the human-review flag.

## Use it

- **On its own:** No. Put the code of [lst-5.11](lst-5.11.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Import it:** save the code in your project as `lst_5_14.py`, then `from lst_5_14 import reflection_terminator_node, dlq_node`. Keep `from __future__ import annotations` as its first line.
- **File:** [chapters/ch05/lst-5.14.py](../chapters/ch05/lst-5.14.py) (chapter 5)
