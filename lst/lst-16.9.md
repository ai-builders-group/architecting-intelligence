# Model adapter release pipeline (lst-16.9)

Models training provenance, evaluation gates, and deployment state, with endpoint metric polling and rollback decisions.

## Known problems

- **16.9** rolls out without reading the evaluation: a model that failed it, or was trained on contaminated data, still goes to all users. Before `deploy_model`, check that `overall_verdict` is `PASSED`, that harness and job belong together, and that `is_decontaminated` is true. Refuse a harness with a test whose `passed` is `None` too: the verdict ignores it.
- **16.9** looks at the errors only after the minimum time and the minimum number of requests of a phase. With the policy in 16.10, a failing model keeps half of the traffic for at least 24 hours and until it has had 50,000 requests. At full traffic, it keeps all of it until 100,000 requests. Set an alert on the error rate. When it fires, stop the rollout job first, then roll back by hand. Latency and quality aren't looked at earlier either, and a metrics endpoint that doesn't answer is noticed only after the minimum time. By hand means: set `green_pct` to 0 where your router reads it, raise the stored `version` by one, and check that no request reaches the new model. Don't simply start the job again: it begins at SHADOW and rolls out once more.
- **16.9** doesn't store the rollout state yet: `_upsert_deployment_with_version_check` raises until you run its query with your own database client, and until then no traffic moves.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with a database and HTTP metrics endpoints.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `httpx` and `pydantic`).
- **Service:** a database and HTTP metrics endpoints ([all services](../docs/SERVICES.md)).
- **You add:**
  - `_upsert_deployment_with_version_check`, which raises until you write it. Raise an error if the update changes no row: otherwise a second job goes unnoticed.
  - The `model_deployments` table: no file here creates it. Store the deployment in it with version 0 before the first run.
  - The router that splits your traffic by the stored `green_pct`: no file here does that, so a rollback works only once your router reads it.
  - Two endpoints that answer `/metrics/snapshot` with the fields of `MetricSnapshot`, among them `error_count`, `sampled_at` with a time zone, and their own address as `endpoint_id`. If one is missing or wrong, the rollout rolls back.
  - A policy with a HALF phase that ends with FULL, such as [lst-16.10](lst-16.10.md).
- **Use it in your code:** `python tools/get_listing.py lst-16.9` writes `lst_16_9.py`. Then `from lst_16_9 import deploy_model, ModelDeployment, TrainingJob, EvalHarness`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-16-9).
- **File:** [chapters/ch16/lst-16.9.py](../chapters/ch16/lst-16.9.py) (chapter 16)

## Also good to know

- If the rollout job stops, `green_pct` stays as it is, and nothing watches the model. Set an alert on that, and then set `green_pct` to 0 by hand.
- `request_count` and `error_count` must cover only the current phase. Totals since the start reach the required number at once, and old traffic hides new errors.
