# Fine-tuning architecture decision record (lst-15.5)

Validates strategy records with breakeven requirements, LoRA monitoring, failure analysis, observability, and adapter swap constraints.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** The check of the strategy itself: this record accepts fine-tuning on private or fast-changing data. [lst-15.6](lst-15.6.md) checks that.
- **Check that it loads:** `python chapters/ch15/lst-15.5.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-15.5` writes `lst_15_5.py`. Then `from lst_15_5 import FineTuningADR`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-15-4).
- **File:** [chapters/ch15/lst-15.5.py](../chapters/ch15/lst-15.5.py) (chapter 15)

## Also good to know

- Every positive payback time passes, decades too. Compare `breakeven_days` with your planning horizon yourself.
- The time budget for loading an adapter is infinite by default, so that check never fails, and it assumes 16.8 MB. Set `swap_latency_budget_ms` and `adapter_size_gb`.
