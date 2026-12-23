# Adaptive supervision circuit breaker (lst-7.26)

Tracks rejection history and review queue depth to change supervision modes and route flagged proposals.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch07/lst-7.26.py`
- **Import it:** save the code in your project as `lst_7_26.py`, then `from lst_7_26 import CircuitBreakerSupervisor`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.26.py](../chapters/ch07/lst-7.26.py) (chapter 7)
