# Redis storage for human approvals (lst-7.15)

Stores proposals, pending notifications, and hash bound decisions in Redis with expiration and first write wins behavior.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-7.13](lst-7.13.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Service:** Redis ([all services](../docs/SERVICES.md)).
- **You add:** A `ttl_seconds` that is at least as long as the deadline of your runs.
- **Use it in your code:** `python tools/get_listing.py lst-7.15` writes `lst_7_15.py`. Then `from lst_7_15 import RedisProposalStorage`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-14).
- **File:** [chapters/ch07/lst-7.15.py](../chapters/ch07/lst-7.15.py) (chapter 7)
