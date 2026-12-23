# Net routing benefit calculator (lst-4.4)

Calculates routing savings, failure penalties, router overhead, and a rising threshold when one exists. Supply the detection share `d` and loss per missed error `C_silent` in USD. Use the sign of the net benefit for the decision.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch04/lst-4.4.txt` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-4.4` writes `lst_4_4.py`. Then `from lst_4_4 import NRBCalculator, TaskProfile`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-4).
- **File:** [chapters/ch04/lst-4.4.txt](../chapters/ch04/lst-4.4.txt) (chapter 4)
