# Stubbed reasoning strategy comparison (lst-3.15)

Runs a proof query through stubbed reasoning strategies and prints confidence, timing, node counts, pruning, and timeout fields.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes. It prints a comparison of three reasoning levels, with a stub in place of the model.
- **Install:** Python 3.12 or newer. No packages.
- **You add:** For real calls, `ReasoningEngine`, `ReasoningBudget` and `ReasoningStrategy` from [lst-3.14](lst-3.14.md) in place of the three here, your own client and the names of real models. Remove the line with `trace.summary()`: the trace in 3.14 has none.
- **Run:** `python chapters/ch03/lst-3.15.py`
- **Use it in your code:** `python tools/get_listing.py lst-3.15` writes `lst_3_15.py`. Then `from lst_3_15 import run_all_levels, ReasoningEngine`.
- **File:** [chapters/ch03/lst-3.15.py](../chapters/ch03/lst-3.15.py) (chapter 3)
