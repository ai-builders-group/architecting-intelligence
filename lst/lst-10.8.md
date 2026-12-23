# Multi-query transformation sketch (lst-10.8)

Outlines query decomposition and redundancy pruning, with placeholder candidate parsing and similarity checks.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer. No packages.
- **You add:**
  - `TransformedQuery`, `TransformStrategy`, the import of `Any` and the parsing of the model's answer.
  - The similarity check: `is_redundant` is always `False`, so nothing is dropped, whatever `rationale` says.
- **File:** [chapters/ch10/lst-10.8.py](../chapters/ch10/lst-10.8.py) (chapter 10)
