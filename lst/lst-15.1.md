# Knowledge substrate cost router (lst-15.1)

Routes knowledge to weights, context, or compute using privacy, volatility, exactness, reasoning, and estimated lifetime costs.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch15/lst-15.1.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-15.1` writes `lst_15_1.py`. Then `from lst_15_1 import route_knowledge, KnowledgeCharacteristics`.
- **File:** [chapters/ch15/lst-15.1.py](../chapters/ch15/lst-15.1.py) (chapter 15)

## Also good to know

- The default `latency_penalty_usd_per_ms` adds $0.20 to every context query, far more than its tokens cost, and can decide the route. Set your own value, or 0.
- Fine-tuning is priced as a single training run, even with two updates a week. Add the cost of each new run, or check with [lst-15.6](lst-15.6.md).
- With the default `latency_sla_ms` of 1,000, `requires_reasoning` never leads to `COMPUTE` for shared knowledge, because that is fixed at 15,000 ms. Pass at least 15,000 if you can wait.
