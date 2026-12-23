# Flight booking and cancellation activities (lst-6.15)

Defines Temporal activities that call booking and cancellation endpoints with derived idempotency keys and return booking or refund details.

## Known problems

- **6.15** returns normally for `non_refundable` and `travel_credit`, so **6.14** reports `compensated` although the money isn't back. 6.14 doesn't look at what an undo returns. Let yours raise a non-retryable error for these two: then 6.14 reports `compensation_failed` and calls `escalate_to_human`.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with a Temporal server and an HTTP API endpoint.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `httpx`, `pydantic` and `temporalio`).
- **Service:** a Temporal server and an HTTP API endpoint ([all services](../docs/SERVICES.md)).
- **You add:**
  - The addresses of your own booking service: the ones here are made up.
  - The same `tenant_id`, `order_id`, `version` and `leg_id` for a booking and its undo: otherwise the undo doesn't find it.
  - A Temporal worker that registers both activities.
- **Use it in your code:** `python tools/get_listing.py lst-6.15` writes `lst_6_15.py`. Then `from lst_6_15 import book_flight, cancel_flight`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-6-14).
- **File:** [chapters/ch06/lst-6.15.py](../chapters/ch06/lst-6.15.py) (chapter 6)
