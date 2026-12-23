# Email approval request notifier (lst-7.18)

Sends proposal details and a review link through SMTP, explaining that decisions require an authenticated submission.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an SMTP server.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/services.txt` (it needs `aiosmtplib`).
- **Service:** an SMTP server ([setup notes](../docs/SERVICES.md)).
- **You add:** Your mail server and the address of your own review page.
- **Import it:** save the code in your project as `lst_7_18.py`, then `from lst_7_18 import EmailNotifier`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.18.py](../chapters/ch07/lst-7.18.py) (chapter 7)
