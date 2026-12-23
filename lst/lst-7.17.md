# Slack approval request notifier (lst-7.17)

Posts proposal details and approval or rejection buttons that reference the displayed proposal to a Slack webhook, and resolves a click only against the proposal still pending.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with a Slack webhook.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `aiohttp`).
- **Service:** a Slack webhook ([all services](../docs/SERVICES.md)).
- **You add:** The address of your Slack webhook, and an endpoint that receives the clicks.
- **Use it in your code:** `python tools/get_listing.py lst-7.17` writes `lst_7_17.py`. Then `from lst_7_17 import SlackNotifier, resolve_click`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-14).
- **File:** [chapters/ch07/lst-7.17.py](../chapters/ch07/lst-7.17.py) (chapter 7)
