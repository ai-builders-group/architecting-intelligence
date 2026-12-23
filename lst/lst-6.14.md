# Saga orchestration with reverse compensation (lst-6.14)

Executes saga activities sequentially, compensates completed steps and a non-final in-flight step in reverse order, escalates an unresolved final step for reconciliation, and escalates compensation failures.

## Known problems

- **6.14 and 6.18** run a forward activity up to three times, also after a timeout that came after the booking. Make each one idempotent by its business key, or a customer can be booked or charged twice.
- **6.15** returns normally for `non_refundable` and `travel_credit`, so **6.14** reports `compensated` although the money isn't back. 6.14 doesn't look at what an undo returns. Let yours raise a non-retryable error for these two: then 6.14 reports `compensation_failed` and calls `escalate_to_human`.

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
  - `data_converter=pydantic_data_converter` from `temporalio.contrib.pydantic`, on the client that starts the saga and on the one that the worker uses: the default converter refuses the time limits of the steps, so the saga doesn't start.
  - A Temporal worker that registers the workflow and all these activities. No file here contains one.
- **Use it in your code:** `python tools/get_listing.py lst-6.14` writes `lst_6_14.py`. Then `from lst_6_14 import SagaOrchestrator, SagaDefinition`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-6-14).
- **File:** [chapters/ch06/lst-6.14.py](../chapters/ch06/lst-6.14.py) (chapter 6)
