# Staged rollout traffic policy (lst-16.10)

Configures shadow, canary, and later rollout phases with traffic percentages, minimum durations, sample counts, and metric thresholds.

## Known problems

- **16.9** looks at the errors only after the minimum time and the minimum number of requests of a phase. With the policy in 16.10, a failing model keeps half of the traffic for at least 24 hours and until it has had 50,000 requests. At full traffic, it keeps all of it until 100,000 requests. Set an alert on the error rate. When it fires, stop the rollout job first, then roll back by hand. Latency and quality aren't looked at earlier either, and a metrics endpoint that doesn't answer is noticed only after the minimum time. By hand means: set `green_pct` to 0 where your router reads it, raise the stored `version` by one, and check that no request reaches the new model. Don't simply start the job again: it begins at SHADOW and rolls out once more.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **You add:** [lst-16.9](lst-16.9.md), which reads this policy. If you change it, keep HALF, and FULL as the last phase: without HALF, the rollout rolls back before FULL.
- **Check that it loads:** `python chapters/ch16/lst-16.10.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-16.10` writes `lst_16_10.py`. Then `from lst_16_10 import TrafficPolicy, RolloutPhase`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-16-9).
- **File:** [chapters/ch16/lst-16.10.py](../chapters/ch16/lst-16.10.py) (chapter 16)

## Also good to know

- SHADOW sends the new model no requests but waits for 500. Copy requests to it yourself, or the rollout never leaves this phase.
