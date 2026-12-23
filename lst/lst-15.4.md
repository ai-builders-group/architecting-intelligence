# Fine-tuning breakeven cost model (lst-15.4)

Compares retrieval and fine-tuning costs, including shared GPU reservations and adapter transfer latency, and calculates when breakeven occurs.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch15/lst-15.4.py`
- **Import it:** save the code in your project as `lst_15_4.py`, then `from lst_15_4 import BreakevenAnalysis, InfrastructureProfile`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch15/lst-15.4.py](../chapters/ch15/lst-15.4.py) (chapter 15)
