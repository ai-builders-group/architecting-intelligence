# Verifier consensus escalation sketch (lst-7.24)

Outlines parallel verifier voting and escalation thresholds. It compares the tool and its arguments, and raises until you connect a verifier model.

## Known problems

- **7.24** has no verifier model yet: `_verify_single` raises until you call one there, and until then no proposal runs on its own.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `_verify_single`, the call to your verifier model: it raises until you write it. Its decision needs the form `{"tool": ..., "args": ...}`: any other form counts as disagreement.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-23).
- **File:** [chapters/ch07/lst-7.24.py](../chapters/ch07/lst-7.24.py) (chapter 7)
