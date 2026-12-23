# ReAct graph with bounded retries (lst-5.10)

Builds and invokes a LangGraph loop with stub nodes, critique-driven completion, retry routing, and a human-escalation branch.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes. It runs the graph with stub nodes and prints whether it finished (`True`).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `langgraph`).
- **You add:** The model calls: the graph's nodes are stubs.
- **Run:** `python chapters/ch05/lst-5.10.py`
- **Use it in your code:** `python tools/get_listing.py lst-5.10` writes `lst_5_10.py`. Then `from lst_5_10 import build_react_graph, AgenticState`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-5-10).
- **File:** [chapters/ch05/lst-5.10.py](../chapters/ch05/lst-5.10.py) (chapter 5)
