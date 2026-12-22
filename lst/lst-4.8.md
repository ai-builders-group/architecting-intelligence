# Retry and escalation loop sketch (lst-4.8)

Outlines tier escalation with validation, transient retries, backoff, failure context, provider-error handling, and a terminal exit for safety refusals. The commit method raises until you write it.

- **Chapter:** 04
- **Class:** Sketch
- **Needs:** Python 3.12+; `pydantic`, `structlog` (`pip install -r requirements/core.txt`); your own `schemas`, `clients` and `telemetry` modules
- **File:** [chapters/ch04/lst-4.8.txt](../chapters/ch04/lst-4.8.txt)
