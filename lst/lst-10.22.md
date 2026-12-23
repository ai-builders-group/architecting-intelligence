# Leiden graph community detection (lst-10.22)

Calls Neo4j Graph Data Science to write community identifiers and returns the community count and modularity.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with Neo4j with Graph Data Science.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Service:** Neo4j with Graph Data Science ([setup notes](../docs/SERVICES.md)).
- **You add:** The connection to your graph database.
- **Import it:** save the code in your project as `lst_10_22.py`, then `from lst_10_22 import run_leiden_gds`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch10/lst-10.22.py](../chapters/ch10/lst-10.22.py) (chapter 10)
