# Sliding query frequency metrics (lst-9.39)

Records query timestamps in a bounded queue and extrapolates hourly query frequency from a sliding time window.

## Known problems

- **9.39** counts the queries of its own process only. With 50 processes, each one sees about a fiftieth of the traffic, so the cache reuse and the daily cost in **9.40** come out wrong. Usually they're far too low, and the budget check can pass although you overspend. With several processes, count in a shared store such as Redis.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **Check that it loads:** `python chapters/ch09/lst-9.39.py`
- **Import it:** save the code in your project as `lst_9_39.py`, then `from lst_9_39 import MetricsStore`.
- **File:** [chapters/ch09/lst-9.39.py](../chapters/ch09/lst-9.39.py) (chapter 9)
