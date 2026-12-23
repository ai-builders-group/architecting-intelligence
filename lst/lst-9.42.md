# Provider cache status inspection (lst-9.42)

Parses cache response headers, flags unexpected misses or partial hits, and invalidates affected local shards.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.36](lst-9.36.md), [lst-9.38](lst-9.38.md) and [lst-9.41](lst-9.41.md) above it, in this order, in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **Use it in your code:** `python tools/get_listing.py lst-9.42` writes `lst_9_42.py`. Then `from lst_9_42 import inspect_cache_status, handle_unexpected_eviction`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-42).
- **File:** [chapters/ch09/lst-9.42.py](../chapters/ch09/lst-9.42.py) (chapter 9)

## Also good to know

- The names of the headers are examples: your provider may use others, or report cached tokens in the reply itself. With the wrong names, `status` stays `unknown`, and nothing is ever detected.
