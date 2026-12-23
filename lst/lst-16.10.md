# Staged rollout traffic policy (lst-16.10)

Configures shadow, canary, and later rollout phases with traffic percentages, minimum durations, sample counts, and metric thresholds.

## Known problems

- **16.9** looks at the errors only after the minimum time and the minimum number of requests of a phase. With the policy in 16.10, a failing model keeps half of the traffic for at least 24 hours and until it has had 50,000 requests. At full traffic, it keeps all of it until 100,000 requests. Set an alert on the error rate. When it fires, stop the rollout job first, then roll back by hand.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **Check that it loads:** `python chapters/ch16/lst-16.10.py`
- **Use it in your code:** `python tools/get_listing.py lst-16.10` writes `lst_16_10.py`. Then `from lst_16_10 import TrafficPolicy, RolloutPhase`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-16-9).
- **File:** [chapters/ch16/lst-16.10.py](../chapters/ch16/lst-16.10.py) (chapter 16)
