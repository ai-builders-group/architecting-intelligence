# Hybrid retrieval with context caching (lst-9.41)

Caches one shard's retrieved context by question, tenant, permissions, and shard, using distributed refresh locks and selectable stale or blocking behavior.

## Known problems

- **9.41** compares the version you pass with the one it cached. Compute that version with 9.38 after every change; until you do, old text can still be served. Compute the new version only once the search can see the change. Otherwise the old text is stored under the new version and stays until it expires, even with `STRONG`. Pass each document's `acl_groups` to 9.38 as well: without them, a change of groups goes unnoticed until you empty the cache. After a deletion or a change of groups, call `purge_shard` in every process. Don't call `invalidate_shard` for it: with `EVENTUAL`, the old text can go out again until the refresh succeeds. The search covers only the shard you pass. Give every chunk's metadata the `domain` that 9.38 sees on its document, or `default`: chunks without it are never found.
- **9.41, 10.3, 10.5 and 10.15** need an `acl_groups text[]` column in `child_chunks`, and all but 10.15 also in `parent_documents`. Until you fill it, every search comes back empty. **10.15** also looks for the tenant under `tenant_id` in the `metadata` of each chunk, not in the column that 10.3 uses: without it, its list is empty too. If everyone in a tenant may read everything, give every row one shared group and pass that.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.36](lst-9.36.md) and [lst-9.38](lst-9.38.md) above it, in this order, in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - A retriever such as the one in [lst-10.3](lst-10.3.md). It must accept `tenant_id`, `filters` and `acl_groups` and apply them to the search: the cache doesn't check them.
  - Tenant and `acl_groups` from the signed-in session, never from the request.
  - A lock such as the one in [lst-9.37](lst-9.37.md), which needs Redis.
  - A size limit: the cache keeps an entry for every question and never drops an old one by itself.
- **Use it in your code:** `python tools/get_listing.py lst-9.41` writes `lst_9_41.py`. Then `from lst_9_41 import HybridLongContextRetriever`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-38).
- **File:** [chapters/ch09/lst-9.41.py](../chapters/ch09/lst-9.41.py) (chapter 9)
