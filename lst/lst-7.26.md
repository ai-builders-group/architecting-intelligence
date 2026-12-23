# Adaptive supervision circuit breaker (lst-7.26)

Tracks rejection history and review queue depth to change supervision modes and route flagged proposals.

## Known problems

- **7.26** lets every unflagged action run by itself, in co-pilot mode too: `gate` ignores that mode, so it changes nothing in **7.25**. When `get_mode()` says `copilot`, send everything to a person yourself.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - A call of `record_escalation` for every request to a person; [lst-7.25](lst-7.25.md) makes it itself.
  - A call of `record_human_decision` for every answer and of `record_expiry` for every request that expires: without them the queue never gets shorter, and shedding never ends.
- **Check that it loads:** `python chapters/ch07/lst-7.26.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-7.26` writes `lst_7_26.py`. Then `from lst_7_26 import CircuitBreakerSupervisor`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-23).
- **File:** [chapters/ch07/lst-7.26.py](../chapters/ch07/lst-7.26.py) (chapter 7)

## Also good to know

- Queue depth and history live in one process. With several workers, or after a restart, they're wrong: keep them in a shared store.
