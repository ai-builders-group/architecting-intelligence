# Model card from pipeline artifacts (lst-16.11)

Builds a model card from training, evaluation, and deployment artifacts, including provenance, benchmark results, intended use, and readiness checks.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-16.9](lst-16.9.md) above it in the same file, with `from __future__ import annotations` only once, as the first line. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `httpx` and `pydantic`).
- **Service:** a database and HTTP metrics endpoints ([all services](../docs/SERVICES.md)).
- **Use it in your code:** `python tools/get_listing.py lst-16.11` writes `lst_16_11.py`. Then `from lst_16_11 import ModelCard`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-16-11).
- **File:** [chapters/ch16/lst-16.11.py](../chapters/ch16/lst-16.11.py) (chapter 16)

## Also good to know

- `is_production_ready` doesn't check that job, harness and deployment belong together, that the job is finished, or that nothing was rolled back. Check that yourself.
- The interval isn't Wilson's, whatever the comment says: a perfect score gives (1.0, 1.0), even with five samples.
