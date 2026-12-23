# Reflection state and critique memory (lst-5.11)

Defines reflection-loop state with attempt counts, cumulative critiques, a validated result, a human-review flag, and resource totals.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch05/lst-5.11.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-5.11` writes `lst_5_11.py`. Then `from lst_5_11 import ReflectionState, Critique`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-5-11).
- **File:** [chapters/ch05/lst-5.11.py](../chapters/ch05/lst-5.11.py) (chapter 5)
