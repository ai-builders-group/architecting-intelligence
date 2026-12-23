# Circuit breaker fallback sketch (lst-4.6)

Outlines confidence-based tier selection with endpoint circuit breakers, cooldown probes, outcome reporting, and telemetry.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **You add:** The modules `router`, `schemas` and `telemetry` that it imports. They aren't in this repository.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-6).
- **File:** [chapters/ch04/lst-4.6.txt](../chapters/ch04/lst-4.6.txt) (chapter 4)

## Also good to know

- The breaker of the fallback tier is never asked, so requests go there even while it's open. Add a second fallback, or refuse them.
