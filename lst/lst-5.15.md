# Reflection graph with critique feedback (lst-5.15)

Builds a LangGraph generation-and-evaluation loop using stub nodes, accumulated critiques, retry limits, and human escalation.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `langgraph` and `pydantic`).
- **You add:** The model calls: the graph's nodes are stubs.
- **Check that it loads:** `python chapters/ch05/lst-5.15.py`
- **Import it:** save the code in your project as `lst_5_15.py`, then `from lst_5_15 import build_reflexion_graph, ReflectionState`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch05/lst-5.15.py](../chapters/ch05/lst-5.15.py) (chapter 5)
