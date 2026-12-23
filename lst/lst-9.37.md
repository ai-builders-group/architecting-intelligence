# Redis lock with ownership tokens (lst-9.37)

Acquires expiring Redis locks and uses token checks to release or extend only the caller's lock.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with Redis.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `redis`).
- **Service:** Redis ([setup notes](../docs/SERVICES.md)).
- **Import it:** save the code in your project as `lst_9_37.py`, then `from lst_9_37 import RedisDistributedLock`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch09/lst-9.37.py](../chapters/ch09/lst-9.37.py) (chapter 9)
