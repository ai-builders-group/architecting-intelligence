# Slack approval request notifier (lst-7.17)

Posts proposal details and approval or rejection buttons that reference the displayed proposal to a Slack webhook, and resolves a click only against the proposal still pending.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with a Slack webhook.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `aiohttp`).
- **Service:** a Slack webhook ([setup notes](../docs/SERVICES.md)).
- **You add:** The address of your Slack webhook, and an endpoint that receives the clicks.
- **Import it:** save the code in your project as `lst_7_17.py`, then `from lst_7_17 import SlackNotifier, resolve_click`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.17.py](../chapters/ch07/lst-7.17.py) (chapter 7)
