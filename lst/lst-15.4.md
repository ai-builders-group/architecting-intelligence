# Fine-tuning breakeven cost model (lst-15.4)

Compares retrieval and fine-tuning costs, including shared GPU reservations and adapter transfer latency, and calculates when breakeven occurs.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch15/lst-15.4.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-15.4` writes `lst_15_4.py`. Then `from lst_15_4 import BreakevenAnalysis, InfrastructureProfile`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-15-4).
- **File:** [chapters/ch15/lst-15.4.py](../chapters/ch15/lst-15.4.py) (chapter 15)
