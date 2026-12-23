# Saga orchestration with reverse compensation (lst-6.14)

Executes saga activities sequentially, compensates completed steps and a non-final in-flight step in reverse order, escalates an unresolved final step for reconciliation, and escalates compensation failures.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with a Temporal server.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `pydantic`, `structlog` and `temporalio`).
- **Service:** a Temporal server ([all services](../docs/SERVICES.md)).
- **You add:**
  - The activities of your saga's steps. Every undo must find its booking by the business key, count a missing booking as cancelled, and refuse a booking that arrives later.
  - `escalate_to_human`, an activity that reaches a person.
  - A `resolve_activity` for the last step, which looks up whether it went through: without one, an unknown outcome undoes nothing and goes to a person.
  - A reaction to the statuses `compensation_failed` and `needs_reconciliation`: then something is still booked or unclear.
  - A Temporal worker that registers the workflow and all these activities. No file here contains one.
- **Use it in your code:** `python tools/get_listing.py lst-6.14` writes `lst_6_14.py`. Then `from lst_6_14 import SagaOrchestrator, SagaDefinition`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-6-14).
- **File:** [chapters/ch06/lst-6.14.py](../chapters/ch06/lst-6.14.py) (chapter 6)
