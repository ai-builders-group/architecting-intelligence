# Validation routing with retry limits (lst-5.3)

Returns extraction-validation updates and routes to analysis, another extraction attempt, or human review based on validation and retry count.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **Check that it loads:** `python chapters/ch05/lst-5.3.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-5.3` writes `lst_5_3.py`. Then `from lst_5_3 import observe_validation, route_after_validation`.
- **File:** [chapters/ch05/lst-5.3.py](../chapters/ch05/lst-5.3.py) (chapter 5)
