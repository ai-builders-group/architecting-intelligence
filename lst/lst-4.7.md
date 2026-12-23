# Speculative tier execution sketch (lst-4.7)

Outlines parallel tier execution for uncertain, side-effect-free requests, preferring a valid fast result and cancelling remaining tasks.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **You add:** The modules `clients`, `schemas` and `telemetry` that it imports. They aren't in this repository.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-7).
- **File:** [chapters/ch04/lst-4.7.txt](../chapters/ch04/lst-4.7.txt) (chapter 4)

## Also good to know

- Below a confidence of 0.60, the predicted tier runs alone, without a check or a fallback. Send such requests to your fallback tier before you call this.
