# Partial document update invalidation (lst-9.13)

Outlines selecting affected chunks from changed lines, with full invalidation for contextual prepending and late chunking.

## Known problems

- **9.13** misses text that was added at the end of a document, unless the strategy is `contextual_prepend` or `late_chunking`: no old chunk holds that line, so nothing is indexed again and the addition is never found. Handle added lines yourself.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer. No packages.
- **You add:** `get_all_chunk_ids` and `get_chunks_containing_lines`.
- **File:** [chapters/ch09/lst-9.13.py](../chapters/ch09/lst-9.13.py) (chapter 9)
