# Ontology drift and guarded rule updates (lst-11.9)

Measures embedding and rule drift, proposes changes from execution traces, checks rejected examples, and gates updates with approval and backoff.

## Known problems

- **11.9** puts approved rules live only in the memory of its own process. After a restart, or in another process, the old rules are back. Store the rules and their version yourself after `release`, and load them at the start.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `numpy` and `pydantic`).
- **You add:**
  - Your own model client and rule evaluator: the file defines only what they must offer.
  - A person who puts a prepared version live with `release(update, approved_by)`: `run_cycle` only prepares it.
- **Check that it loads:** `python chapters/ch11/lst-11.9.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-11.9` writes `lst_11_9.py`. Then `from lst_11_9 import OntologyDriftDetector, trigger_meta_review`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-11-9).
- **File:** [chapters/ch11/lst-11.9.py](../chapters/ch11/lst-11.9.py) (chapter 11)

## Also good to know

- Use guardrail IDs as the keys of `reference_label_distribution`, not intent labels: with other keys, every measurement is `CRITICAL` and calls the model.
- The harness tests only that bad outputs stay rejected, whatever its docstring says. Test good outputs against the new rules before you call `release`.
- Fill `negative_corpus` with outputs that your rules must reject, and go on adding new ones: with an empty list, every proposal passes.
