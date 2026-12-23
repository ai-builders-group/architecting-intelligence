# Cost based context strategy selection (lst-9.40)

Selects retrieval, full context, or hybrid strategies using corpus size, query frequency, cache reuse, consistency, and budget estimates.

## Known problems

- **9.39**: nothing here calls `record_query`. Call it for every query, or the rate stays 0 and the budget check in **9.40** always passes. 9.39 counts the queries of its own process only. With 50 processes, each one sees about a fiftieth of the traffic, so the cache reuse and the daily cost in **9.40** come out wrong. Usually they're far too low, and the budget check can pass although you overspend. With several processes, count in a shared store such as Redis.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.36](lst-9.36.md) and [lst-9.39](lst-9.39.md) above it, in this order, in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **Use it in your code:** `python tools/get_listing.py lst-9.40` writes `lst_9_40.py`. Then `from lst_9_40 import select_context_strategy`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-40).
- **File:** [chapters/ch09/lst-9.40.py](../chapters/ch09/lst-9.40.py) (chapter 9)

## Also good to know

- `cache_ttl_hours` is fixed at half an hour. Set your provider's real time: some keep a cache for only about five minutes, and then full context costs more than estimated.
