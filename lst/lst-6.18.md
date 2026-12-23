# Human approval for saga compensation (lst-6.18)

Extends saga compensation with approval for high-value or unpriced steps, bounded notifications, repeated pages until a person decides, a caller-identifier allowlist, and a manual-resolution report on rejection.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-6.14](lst-6.14.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `pydantic`, `structlog` and `temporalio`).
- **Service:** a Temporal server ([all services](../docs/SERVICES.md)).
- **You add:** The real check of who approves: the list of approvers is an example. The activities of your saga's steps. A Temporal worker that registers the workflow and its activities. No file here contains one.
- **Use it in your code:** `python tools/get_listing.py lst-6.18` writes `lst_6_18.py`. Then `from lst_6_18 import HighValueSaga`.
- **Copied it before?** What changed and what to do: [DATE-NOT-SET](../CHANGELOG.md#entry-6-18) and [December 23, 2026](../CHANGELOG.md#entry-6-14).
- **File:** [chapters/ch06/lst-6.18.py](../chapters/ch06/lst-6.18.py) (chapter 6)
