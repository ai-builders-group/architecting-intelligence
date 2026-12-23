# Transaction approval workflow (lst-6.5)

Coordinates risk scoring and model justification through Temporal activities, automatically approving low-risk transactions and waiting for human decisions on higher-risk ones.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with a Temporal server.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `temporalio`).
- **Service:** a Temporal server ([setup notes](../docs/SERVICES.md)).
- **You add:** A Temporal worker that registers the workflow and its activities. No file here contains one. [lst-6.4](lst-6.4.md) has activities of this kind.
- **Import it:** save the code in your project as `lst_6_5.py`, then `from lst_6_5 import TransactionApprovalWorkflow`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch06/lst-6.5.py](../chapters/ch06/lst-6.5.py) (chapter 6)
