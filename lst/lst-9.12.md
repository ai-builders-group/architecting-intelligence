# Blue green index migration sketch (lst-9.12)

Re-indexes into Green with Blue's pinned parser version and checks each metric's parity against Blue. An empty query set fails. Cutover, dual writes and retiring Blue are in Section 11.5.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer. No packages.
- **You add:**
  - `create_new_index`, `fetch_raw_document`, `chunk_document`, `embed_chunks`, `load_golden_set`, `precision`, `recall` and `blue_index`.
  - The switch to the new index and the end of the old one: the file does neither.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-12).
- **File:** [chapters/ch09/lst-9.12.py](../chapters/ch09/lst-9.12.py) (chapter 9)
