# Router timeout and fallback sketch (lst-4.11)

Outlines router timeouts, confidence fallbacks, error-rate circuit opening, and support or human-queue fallback decisions around a router call that you supply.

## Use it

- **On its own:** No. Put the code of [lst-4.9](lst-4.9.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `_route_internal`, the call to your router, which raises until you write it, and `alert_oncall`, which is a stub.
- **Import it:** save the code in your project as `lst_4_11.py`, then `from lst_4_11 import RobustRouter, RouterConfig`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch04/lst-4.11.py](../chapters/ch04/lst-4.11.py) (chapter 4)
