# Staged rollout traffic policy (lst-16.10)

Configures shadow, canary, and later rollout phases with traffic percentages, minimum durations, sample counts, and metric thresholds.

## Known problems

- **16.9** looks at the errors only after the minimum time and the minimum number of requests of a phase. With the policy in 16.10, a failing model keeps half of the traffic for at least 24 hours and until it has had 50,000 requests. At full traffic, it keeps all of it until 100,000 requests. Set an alert on the error rate. When it fires, stop the rollout job first, then roll back by hand.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **Check that it loads:** `python chapters/ch16/lst-16.10.py`
- **Import it:** save the code in your project as `lst_16_10.py`, then `from lst_16_10 import TrafficPolicy, RolloutPhase`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch16/lst-16.10.py](../chapters/ch16/lst-16.10.py) (chapter 16)
