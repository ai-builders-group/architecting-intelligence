# Router timeout and fallback sketch (lst-4.11)

Outlines router timeouts, confidence fallbacks, error-rate circuit opening, and support or human-queue fallback decisions around a router call that you supply.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-4.9](lst-4.9.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - `_route_internal`, the call to your router, which raises until you write it. If the router blocks, run it with `asyncio.to_thread`, or the timeout can't fire.
  - `alert_oncall`, which is a stub.
- **Use it in your code:** `python tools/get_listing.py lst-4.11` writes `lst_4_11.py`. Then `from lst_4_11 import RobustRouter, RouterConfig`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-11).
- **File:** [chapters/ch04/lst-4.11.py](../chapters/ch04/lst-4.11.py) (chapter 4)

## Also good to know

- `HUMAN_QUEUE` sends nothing to anybody: your code has to put the decision in front of a person.
- The error rate counts all requests since the start or the last recovery. After a long healthy time, an outage opens the circuit very late: count a recent window instead.
- `max_retries` is never read: a failed or slow call goes straight to the fallback.
