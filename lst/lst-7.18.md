# Email approval request notifier (lst-7.18)

Sends proposal details and a review link through SMTP, explaining that decisions require an authenticated submission.

- **Chapter:** 07
- **Class:** Needs service smtp-server
- **Needs:** Python 3.12+; `aiosmtplib` (`pip install -r requirements/services.txt`); an SMTP server (see [SERVICES](../docs/SERVICES.md)); your own signed-in review page
- **Run:** `python chapters/ch07/lst-7.18.py`
- **File:** [chapters/ch07/lst-7.18.py](../chapters/ch07/lst-7.18.py)
