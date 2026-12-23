# Redis storage for human approvals (lst-7.15)

Stores proposals, pending notifications, and hash bound decisions in Redis with expiration and first write wins behavior.

## Use it

- **On its own:** No. Put the code of [lst-7.13](lst-7.13.md) above it in one file.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Service:** Redis ([setup notes](../docs/SERVICES.md)).
- **Import it:** save the code in your project as `lst_7_15.py`, then `from lst_7_15 import RedisProposalStorage`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.15.py](../chapters/ch07/lst-7.15.py) (chapter 7)
