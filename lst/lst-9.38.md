# Merkle corpus and shard versions (lst-9.38)

Hashes documents into domain shards and compares versions to identify changed shards for cache invalidation.

## Known problems

- **9.41** compares the version you pass with the one it cached. Compute that version with 9.38 after every change; until you do, old text can still be served. Compute the new version only once the search can see the change. Otherwise the old text is stored under the new version and stays until it expires, even with `STRONG`. Pass each document's `acl_groups` to 9.38 as well: without them, a change of groups goes unnoticed until you empty the cache. After a deletion or a change of groups, call `purge_shard` in every process. Don't call `invalidate_shard` for it: with `EVENTUAL`, the old text can go out again until the refresh succeeds. The search covers only the shard you pass. Give every chunk's metadata the `domain` that 9.38 sees on its document, or `default`: chunks without it are never found.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.38.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.38` writes `lst_9_38.py`. Then `from lst_9_38 import compute_merkle_root, detect_changed_shards`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-38).
- **File:** [chapters/ch09/lst-9.38.py](../chapters/ch09/lst-9.38.py) (chapter 9)
