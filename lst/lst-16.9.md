# Model adapter release pipeline (lst-16.9)

Models training provenance, evaluation gates, and deployment state, with endpoint metric polling and rollback decisions.

## Known problems

- **16.9** doesn't store the rollout state yet: `_upsert_deployment_with_version_check` raises until you run its query with your own database client, and until then no traffic moves.
- **16.9** looks at the errors only after the minimum time and the minimum number of requests of a phase. With the policy in 16.10, a failing model keeps half of the traffic for at least 24 hours and until it has had 50,000 requests. At full traffic, it keeps all of it until 100,000 requests. Set an alert on the error rate. When it fires, stop the rollout job first, then roll back by hand.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with a database and HTTP metrics endpoints.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `httpx` and `pydantic`).
- **Service:** a database and HTTP metrics endpoints ([setup notes](../docs/SERVICES.md)).
- **You add:** `_upsert_deployment_with_version_check`, which raises until you write it, and the `model_deployments` table: no file here creates it.
- **Import it:** save the code in your project as `lst_16_9.py`, then `from lst_16_9 import TrainingJob, EvalHarness`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch16/lst-16.9.py](../chapters/ch16/lst-16.9.py) (chapter 16)
