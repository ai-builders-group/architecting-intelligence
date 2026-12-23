# Human review with backpressure (lst-7.4)

Outlines a review node that rejects saturated queues and returns approval, rejection, or timeout responses.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.2](lst-7.2.md) and [lst-7.6](lst-7.6.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `admit`, `ask_human` and your own `AgentState` with the fields `proposal`, `confidence`, `escalation_threshold` and `mandatory_review`. Your own risk rules set `mandatory_review`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-1).
- **File:** [chapters/ch07/lst-7.4.py](../chapters/ch07/lst-7.4.py) (chapter 7)

## Also good to know

- `should_admit_escalation` also answers `False` if the confidence is high enough, and this node calls that a full queue. Use the node only for mandatory or uncertain actions.
