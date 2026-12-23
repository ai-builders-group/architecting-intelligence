# Dynamic context allocation (lst-9.30)

Packs retrieval results, history, and scratchpad content by priority and relevance while tracking token utilization and evictions.

## Use it

- **On its own:** No. Put the code of [lst-9.29](lst-9.29.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `tiktoken`).
- **Import it:** save the code in your project as `lst_9_30.py`, then `from lst_9_30 import DynamicAllocator`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.30.py](../chapters/ch09/lst-9.30.py) (chapter 9)
