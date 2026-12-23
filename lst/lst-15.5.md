# Fine-tuning architecture decision record (lst-15.5)

Validates strategy records with breakeven requirements, LoRA monitoring, failure analysis, observability, and adapter swap constraints.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch15/lst-15.5.py`
- **Use it in your code:** `python tools/get_listing.py lst-15.5` writes `lst_15_5.py`. Then `from lst_15_5 import FineTuningADR`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-15-4).
- **File:** [chapters/ch15/lst-15.5.py](../chapters/ch15/lst-15.5.py) (chapter 15)
