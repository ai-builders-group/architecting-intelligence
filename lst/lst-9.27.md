# Redis rate limiting with local fallback (lst-9.27)

Uses Redis counters for shared limits and a bounded local token bucket when Redis fails, rejecting requests after timeout.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with Redis.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `redis`).
- **Service:** Redis ([all services](../docs/SERVICES.md)).
- **You add:** A log or an alert in `_log_fallback_usage`: it's empty, so calls that the local reserve lets through aren't recorded. Only a printed line says that Redis is down.
- **Use it in your code:** `python tools/get_listing.py lst-9.27` writes `lst_9_27.py`. Then `from lst_9_27 import FailsafeRateLimiter`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-6).
- **File:** [chapters/ch09/lst-9.27.py](../chapters/ch09/lst-9.27.py) (chapter 9)

## Also good to know

- Set `local_emergency_rate` whenever you change `max_requests`: it stays at 150 a minute for each process, whatever your limit is.
- Set `socket_timeout` on your Redis client: the call blocks the event loop, so `timeout_sec` can't stop it when Redis hangs.
