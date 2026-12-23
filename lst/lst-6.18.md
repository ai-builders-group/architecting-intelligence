# Human approval for saga compensation (lst-6.18)

Extends saga compensation with approval for high-value or unpriced steps, bounded notifications, repeated pages until a person decides, a caller-identifier allowlist, and a manual-resolution report on rejection.

## Known problems

- **6.14 and 6.18** run a forward activity up to three times, also after a timeout that came after the booking. Make each one idempotent by its business key, or a customer can be booked or charged twice.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-6.14](lst-6.14.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `pydantic`, `structlog` and `temporalio`).
- **Service:** a Temporal server ([all services](../docs/SERVICES.md)).
- **You add:**
  - The activities of your saga's steps, with what [lst-6.14](lst-6.14.md) asks of every undo. Each step's result must hold `cost_usd`: without it, every undo waits for a person.
  - Your own limit in `APPROVAL_ABOVE_USD`: the $10,000 is an example. Up to that sum everything is undone without a person, but not if a step before the last one fails: it has no result, so the undo waits for a person, however small the sum.
  - The real check of who approves: the names in `APPROVERS` are examples.
  - The activities `notify_human`, `escalate_compensation` and `escalate_to_human`, which reach a person.
  - A reaction to the status `manual_resolution`: a person refused the undo, and the charges remain.
  - `data_converter=pydantic_data_converter` from `temporalio.contrib.pydantic`, on the client that starts the saga and on the one that the worker uses: the default converter refuses the time limits of the steps, so the saga doesn't start.
  - A Temporal worker that registers the workflow and all these activities. No file here contains one.
- **Use it in your code:** `python tools/get_listing.py lst-6.18` writes `lst_6_18.py`. Then `from lst_6_18 import HighValueSaga`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-6-18) and [December 23, 2026](../CHANGELOG.md#entry-6-14).
- **File:** [chapters/ch06/lst-6.18.py](../chapters/ch06/lst-6.18.py) (chapter 6)
