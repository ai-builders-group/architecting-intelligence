# Validation routing with retry limits (lst-5.3)

Returns extraction-validation updates and routes to analysis, another extraction attempt, or human review based on validation and retry count.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **Check that it loads:** `python chapters/ch05/lst-5.3.py`
- **Import it:** save the code in your project as `lst_5_3.py`, then `from lst_5_3 import observe_validation, route_after_validation`.
- **File:** [chapters/ch05/lst-5.3.py](../chapters/ch05/lst-5.3.py) (chapter 5)
