# Net routing benefit calculator (lst-4.4)

Calculates routing savings, failure penalties, router overhead, and a rising threshold when one exists. Supply the detection share `d` and loss per missed error `C_silent` in USD. Use the sign of the net benefit for the decision.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch04/lst-4.4.txt`
- **Import it:** save the code in your project as `lst_4_4.py`, then `from lst_4_4 import NRBCalculator, TaskProfile`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch04/lst-4.4.txt](../chapters/ch04/lst-4.4.txt) (chapter 4)
