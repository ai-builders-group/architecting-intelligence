# Model card from pipeline artifacts (lst-16.11)

Builds a model card from training, evaluation, and deployment artifacts, including provenance, benchmark results, intended use, and readiness checks.

## Use it

- **On its own:** No. Put the code of [lst-16.9](lst-16.9.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `httpx` and `pydantic`).
- **Service:** a database and HTTP metrics endpoints ([setup notes](../docs/SERVICES.md)).
- **Import it:** save the code in your project as `lst_16_11.py`, then `from lst_16_11 import ModelCard`. Keep `from __future__ import annotations` as its first line.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch16/lst-16.11.py](../chapters/ch16/lst-16.11.py) (chapter 16)
