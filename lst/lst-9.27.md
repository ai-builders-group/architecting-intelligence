# Redis rate limiting with local fallback (lst-9.27)

Uses Redis counters for shared limits and a bounded local token bucket when Redis fails, rejecting requests after timeout.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with Redis.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `redis`).
- **Service:** Redis ([setup notes](../docs/SERVICES.md)).
- **Import it:** save the code in your project as `lst_9_27.py`, then `from lst_9_27 import FailsafeRateLimiter`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.27.py](../chapters/ch09/lst-9.27.py) (chapter 9)
