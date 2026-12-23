# Human approval for saga compensation (lst-6.18)

Extends saga compensation with approval for high-value or unpriced steps, bounded notifications, repeated pages until a person decides, a caller-identifier allowlist, and a manual-resolution report on rejection.

## Use it

- **On its own:** No. Put the code of [lst-6.14](lst-6.14.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `pydantic`, `structlog` and `temporalio`).
- **Service:** a Temporal server ([setup notes](../docs/SERVICES.md)).
- **You add:** The real check of who approves: the list of approvers is an example. The activities of your saga's steps. A Temporal worker that registers the workflow and its activities. No file here contains one.
- **Import it:** save the code in your project as `lst_6_18.py`, then `from lst_6_18 import HighValueSaga`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch06/lst-6.18.py](../chapters/ch06/lst-6.18.py) (chapter 6)
