# In-memory event vector buffer (lst-11.13)

Stores unit-length event embeddings in a Faiss index, skips duplicate hashes, filters search results by time, and returns cosine similarity clamped to [0, 1].

## Known problems

- **11.12** leaves `metadata` and `event_id` out of `content_hash`. If two events of the same moment differ only there, **11.13** drops the second, for example the same error in two tenants. Put what tells them apart into `source` or `content`.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-11.12](lst-11.12.md) above it in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `faiss-cpu`, `numpy` and `pydantic`).
- **You add:** A filter by tenant and user, or a separate `HotBuffer` for everybody who may see the same events: `search` returns all events to anyone.
- **Use it in your code:** `python tools/get_listing.py lst-11.13` writes `lst_11_13.py`. Then `from lst_11_13 import HotBuffer`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-11-13).
- **File:** [chapters/ch11/lst-11.13.py](../chapters/ch11/lst-11.13.py) (chapter 11)

## Also good to know

- `search` never finds events older than `ttl_hours`, although `add` returns `True` for them. Send older events to your archive.
