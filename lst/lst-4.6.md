# Circuit breaker fallback sketch (lst-4.6)

Outlines confidence-based tier selection with endpoint circuit breakers, cooldown probes, outcome reporting, and telemetry.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **You add:** The modules `router`, `schemas` and `telemetry` that it imports. They aren't in this repository.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch04/lst-4.6.txt](../chapters/ch04/lst-4.6.txt) (chapter 4)
