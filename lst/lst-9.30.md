# Dynamic context allocation (lst-9.30)

Packs retrieval results, history, and scratchpad content by priority and relevance while tracking token utilization and evictions.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.29](lst-9.29.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `tiktoken`).
- **You add:** A check before you send: `total_tokens` must not exceed `total_context` minus `reserved_output`. A `utilization` below 1.0 doesn't mean that there's room for the answer.
- **Use it in your code:** `python tools/get_listing.py lst-9.30` writes `lst_9_30.py`. Then `from lst_9_30 import DynamicAllocator`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-30).
- **File:** [chapters/ch09/lst-9.30.py](../chapters/ch09/lst-9.30.py) (chapter 9)
