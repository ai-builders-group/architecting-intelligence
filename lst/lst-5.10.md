# ReAct graph with bounded retries (lst-5.10)

Builds and invokes a LangGraph loop with stub nodes, critique-driven completion, retry routing, and a human-escalation branch.

## Use it

- **On its own:** Yes. It runs the graph with stub nodes and prints whether it finished (`True`).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `langgraph`).
- **You add:** The model calls: the graph's nodes are stubs.
- **Run:** `python chapters/ch05/lst-5.10.py`
- **Import it:** save the code in your project as `lst_5_10.py`, then `from lst_5_10 import build_react_graph, AgenticState`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch05/lst-5.10.py](../chapters/ch05/lst-5.10.py) (chapter 5)
