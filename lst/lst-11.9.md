# Ontology drift and guarded rule updates (lst-11.9)

Measures embedding and rule drift, proposes changes from execution traces, checks rejected examples, and gates updates with approval and backoff.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy` and `pydantic`).
- **You add:** Your own model client and rule evaluator: the file defines only what they must offer.
- **Check that it loads:** `python chapters/ch11/lst-11.9.py`
- **Use it in your code:** `python tools/get_listing.py lst-11.9` writes `lst_11_9.py`. Then `from lst_11_9 import OntologyDriftDetector, trigger_meta_review`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-11-9).
- **File:** [chapters/ch11/lst-11.9.py](../chapters/ch11/lst-11.9.py) (chapter 11)
