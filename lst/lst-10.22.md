# Leiden graph community detection (lst-10.22)

Calls Neo4j Graph Data Science to write community identifiers and returns the community count and modularity.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with Neo4j with Graph Data Science.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Service:** Neo4j with Graph Data Science ([all services](../docs/SERVICES.md)).
- **You add:**
  - The connection to your graph database.
  - The graph projection `knowledge_graph`: no file here creates it. Its relationships must be undirected, or Leiden doesn't run.
- **Use it in your code:** `python tools/get_listing.py lst-10.22` writes `lst_10_22.py`. Then `from lst_10_22 import run_leiden_gds`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-10-22).
- **File:** [chapters/ch10/lst-10.22.py](../chapters/ch10/lst-10.22.py) (chapter 10)

## Also good to know

- Nodes that were written after the projection get no `community_id`. Drop the projection and make it again before each run.
