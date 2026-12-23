# Redis lock with ownership tokens (lst-9.37)

Acquires expiring Redis locks and uses token checks to release or extend only the caller's lock.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with Redis.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `redis`).
- **Service:** Redis ([all services](../docs/SERVICES.md)).
- **Use it in your code:** `python tools/get_listing.py lst-9.37` writes `lst_9_37.py`. Then `from lst_9_37 import RedisDistributedLock`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-6).
- **File:** [chapters/ch09/lst-9.37.py](../chapters/ch09/lst-9.37.py) (chapter 9)
