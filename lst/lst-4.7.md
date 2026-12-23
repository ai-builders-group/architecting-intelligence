# Speculative tier execution sketch (lst-4.7)

Outlines parallel tier execution for uncertain, side-effect-free requests, preferring a valid fast result and cancelling remaining tasks.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **You add:** The modules `clients`, `schemas` and `telemetry` that it imports. They aren't in this repository.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch04/lst-4.7.txt](../chapters/ch04/lst-4.7.txt) (chapter 4)
