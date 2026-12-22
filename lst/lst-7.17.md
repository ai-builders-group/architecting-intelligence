# Slack approval request notifier (lst-7.17)

Posts proposal details and approval or rejection buttons that reference the displayed proposal to a Slack webhook, and resolves a click only against the proposal still pending.

- **Chapter:** 07
- **Class:** Needs service slack-webhook
- **Needs:** Python 3.12+; `aiohttp` (`pip install -r requirements/services.txt`); a Slack webhook (see [SERVICES](../docs/SERVICES.md))
- **Run:** `python chapters/ch07/lst-7.17.py`
- **File:** [chapters/ch07/lst-7.17.py](../chapters/ch07/lst-7.17.py)
