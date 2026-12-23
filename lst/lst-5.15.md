# Reflection graph with critique feedback (lst-5.15)

Builds a LangGraph generation-and-evaluation loop using stub nodes, accumulated critiques, retry limits, and human escalation.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `langgraph` and `pydantic`).
- **You add:** The model calls: the graph's nodes are stubs.
- **Check that it loads:** `python chapters/ch05/lst-5.15.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-5.15` writes `lst_5_15.py`. Then `from lst_5_15 import build_reflexion_graph, ReflectionState`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-5-8).
- **File:** [chapters/ch05/lst-5.15.py](../chapters/ch05/lst-5.15.py) (chapter 5)
