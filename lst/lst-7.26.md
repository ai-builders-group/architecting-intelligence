# Adaptive supervision circuit breaker (lst-7.26)

Tracks rejection history and review queue depth to change supervision modes and route flagged proposals.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch07/lst-7.26.py`
- **Use it in your code:** `python tools/get_listing.py lst-7.26` writes `lst_7_26.py`. Then `from lst_7_26 import CircuitBreakerSupervisor`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-23).
- **File:** [chapters/ch07/lst-7.26.py](../chapters/ch07/lst-7.26.py) (chapter 7)
