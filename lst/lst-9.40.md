# Cost based context strategy selection (lst-9.40)

Selects retrieval, full context, or hybrid strategies using corpus size, query frequency, cache reuse, consistency, and budget estimates.

## Known problems

- **9.39** counts the queries of its own process only. With 50 processes, each one sees about a fiftieth of the traffic, so the cache reuse and the daily cost in **9.40** come out wrong. Usually they're far too low, and the budget check can pass although you overspend. With several processes, count in a shared store such as Redis.

## Use it

- **On its own:** No. Put the code of [lst-9.36](lst-9.36.md) and [lst-9.39](lst-9.39.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **Import it:** save the code in your project as `lst_9_40.py`, then `from lst_9_40 import select_context_strategy`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.40.py](../chapters/ch09/lst-9.40.py) (chapter 9)
