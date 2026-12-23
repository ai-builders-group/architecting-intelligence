# Human approval graph routing (lst-7.16)

Outlines LangGraph routing through human approval, conditional execution, and PostgreSQL checkpointing.

## Known problems

- **7.16** needs `langgraph-checkpoint-postgres` and `psycopg[binary]`, which no requirements file installs. Before the first run, create the saver's tables once with `await AsyncPostgresSaver(pool).setup()`, on connections with `autocommit=True` and `row_factory=dict_row`. Its `AgentState` needs a `mandatory_review` field that your own risk rules set.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing. It takes names from [lst-7.1](lst-7.1.md), [lst-7.13](lst-7.13.md) and [lst-7.14](lst-7.14.md).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt langgraph-checkpoint-postgres "psycopg[binary]"` (it needs `langgraph`, `pydantic`, `langgraph-checkpoint-postgres` and `psycopg[binary]`).
- **Service:** PostgreSQL ([all services](../docs/SERVICES.md)).
- **You add:** `retrieve_node`, `reasoning_node`, `execution_node` and your own `AgentState`. Your own risk rules set its field `mandatory_review`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-1).
- **File:** [chapters/ch07/lst-7.16.py](../chapters/ch07/lst-7.16.py) (chapter 7)

## Also good to know

- `modifications` from a person are never read. If somebody may approve with changes, apply them in your `execution_node`, or the original action runs.
