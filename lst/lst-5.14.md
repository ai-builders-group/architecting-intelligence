# Reflection termination and escalation (lst-5.14)

Routes reflection state to output, generation, or a dead-letter branch, whose node sets the human-review flag.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-5.11](lst-5.11.md) above it in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Use it in your code:** `python tools/get_listing.py lst-5.14` writes `lst_5_14.py`. Then `from lst_5_14 import reflection_terminator_node, dlq_node`.
- **File:** [chapters/ch05/lst-5.14.py](../chapters/ch05/lst-5.14.py) (chapter 5)
