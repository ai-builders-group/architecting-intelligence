# Saga orchestration with reverse compensation (lst-6.14)

Executes saga activities sequentially, compensates completed steps and a non-final in-flight step in reverse order, escalates an unresolved final step for reconciliation, and escalates compensation failures.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with a Temporal server.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/temporal.txt` (it needs `pydantic`, `structlog` and `temporalio`).
- **Service:** a Temporal server ([setup notes](../docs/SERVICES.md)).
- **You add:** The activities of your saga's steps. A Temporal worker that registers the workflow and its activities. No file here contains one.
- **Import it:** save the code in your project as `lst_6_14.py`, then `from lst_6_14 import SagaOrchestrator, SagaDefinition`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch06/lst-6.14.py](../chapters/ch06/lst-6.14.py) (chapter 6)
