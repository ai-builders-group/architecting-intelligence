# Transaction approval workflow (lst-6.5)

Coordinates risk scoring and model justification through Temporal activities, automatically approving low-risk transactions and waiting for human decisions on higher-risk ones.

## Known problems

- **6.5** never reads `amount`: every transaction with a risk score of 0.7 or less is approved without a person, whatever the sum. Add your own limit before anything is approved by itself.
- **6.5** doesn't know who decides: whoever can send the signal `approve` approves. Check the person before you send it, and record who decided.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with a Temporal server.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `temporalio`).
- **Service:** a Temporal server ([all services](../docs/SERVICES.md)).
- **You add:** A Temporal worker that registers the workflow and its activities. No file here contains one. [lst-6.4](lst-6.4.md) has activities of this kind.
- **Use it in your code:** `python tools/get_listing.py lst-6.5` writes `lst_6_5.py`. Then `from lst_6_5 import TransactionApprovalWorkflow`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-6-5).
- **File:** [chapters/ch06/lst-6.5.py](../chapters/ch06/lst-6.5.py) (chapter 6)

## Also good to know

- Nobody is told that a decision is due. Before the wait, add an activity that sends the reviewer the transaction and the reason.
- After 24 hours without an answer, the wait raises an error, and the transaction is never decided. Handle that.
