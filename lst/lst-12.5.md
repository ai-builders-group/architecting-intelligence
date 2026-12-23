# Evaluation identity and comparison receipts (lst-12.5)

Validates runtime identities, comparison plans, and run receipts before checking comparability and attribution eligibility.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch12/lst-12.5.txt` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-12.5` writes `lst_12_5.py`. Then `from lst_12_5 import RuntimeConfiguration, PopulationIdentity`.
- **File:** [chapters/ch12/lst-12.5.txt](../chapters/ch12/lst-12.5.txt) (chapter 12)

## Also good to know

- No verdict compares `realized_route` and `fallback_decisions` with the route you asked for, so a run that fell back can still count. Compare them yourself.
