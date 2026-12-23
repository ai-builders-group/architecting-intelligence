# Flight booking and cancellation activities (lst-6.15)

Defines Temporal activities that call booking and cancellation endpoints with derived idempotency keys and return booking or refund details.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with a Temporal server and an HTTP API endpoint.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `httpx`, `pydantic` and `temporalio`).
- **Service:** a Temporal server and an HTTP API endpoint ([setup notes](../docs/SERVICES.md)).
- **You add:** The addresses of your own booking service: the ones here are made up. A Temporal worker that registers both activities.
- **Import it:** save the code in your project as `lst_6_15.py`, then `from lst_6_15 import book_flight, cancel_flight`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch06/lst-6.15.py](../chapters/ch06/lst-6.15.py) (chapter 6)
