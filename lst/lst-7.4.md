# Human review with backpressure (lst-7.4)

Outlines a review node that rejects saturated queues and returns approval, rejection, or timeout responses.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.2](lst-7.2.md) and [lst-7.6](lst-7.6.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `admit`, `ask_human` and your own `AgentState` with the fields `proposal`, `confidence`, `escalation_threshold` and `mandatory_review`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.4.py](../chapters/ch07/lst-7.4.py) (chapter 7)
