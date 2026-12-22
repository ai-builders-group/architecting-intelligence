# Human approval graph routing (lst-7.16)

Outlines LangGraph routing through human approval, conditional execution, and PostgreSQL checkpointing.

- **Chapter:** 07
- **Class:** Sketch
- **Needs:** Python 3.12+; `langgraph`, `pydantic` (`pip install -r requirements/llm.txt`); `langgraph-checkpoint-postgres`, `psycopg[binary]`; the definitions from [lst-7.1](lst-7.1.md); the tool from [lst-7.14](lst-7.14.md); your own `AgentState` and graph nodes
- **File:** [chapters/ch07/lst-7.16.py](../chapters/ch07/lst-7.16.py)
