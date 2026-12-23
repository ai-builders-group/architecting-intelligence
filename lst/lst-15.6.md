# Retrieval versus fine-tuning decision tree (lst-15.6)

Selects retrieval, LoRA fine-tuning, or RLHF through privacy, volatility, knowledge-type, and economic gates while recording decisions and warnings.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch15/lst-15.6.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-15.6` writes `lst_15_6.py`. Then `from lst_15_6 import fine_tuning_decision_tree, DecisionTreeInput`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-15-4).
- **File:** [chapters/ch15/lst-15.6.py](../chapters/ch15/lst-15.6.py) (chapter 15)

## Also good to know

- Serving the fine-tuned model is priced at $0.0002 per query, and no input changes that. Set the default of `ft_cost_per_query_usd` to your price.
