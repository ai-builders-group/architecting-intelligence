# Provider cache status inspection (lst-9.42)

Parses cache response headers, flags unexpected misses or partial hits, and invalidates affected local shards.

## Use it

- **On its own:** No. Put the code of [lst-9.36](lst-9.36.md), [lst-9.38](lst-9.38.md) and [lst-9.41](lst-9.41.md) above it, in this order, in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **Import it:** save the code in your project as `lst_9_42.py`, then `from lst_9_42 import inspect_cache_status, handle_unexpected_eviction`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.42.py](../chapters/ch09/lst-9.42.py) (chapter 9)
