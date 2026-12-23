# Email approval request notifier (lst-7.18)

Sends proposal details and a review link through SMTP, explaining that decisions require an authenticated submission.

## Known problems

- **7.17 and 7.18** show an unknown cost as $0.00, so the approver thinks that the action is free. Print `unknown` if `estimated_cost` is `None`.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an SMTP server.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `aiosmtplib`).
- **Service:** an SMTP server ([all services](../docs/SERVICES.md)).
- **You add:**
  - Your mail server.
  - Your own review page behind a sign-in, and its address. Without a sign-in, everybody who gets the forwarded mail can decide.
- **Use it in your code:** `python tools/get_listing.py lst-7.18` writes `lst_7_18.py`. Then `from lst_7_18 import EmailNotifier`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-14).
- **File:** [chapters/ch07/lst-7.18.py](../chapters/ch07/lst-7.18.py) (chapter 7)
