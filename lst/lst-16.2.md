# Shared-support KL divergence monitor (lst-16.2)

Computes shared-support KL divergence between model logits with severity classification, inference retries, and a circuit breaker. A failed measurement is `UNKNOWN`, not `NOMINAL`.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `pydantic` and `torch`).
- **You add:**
  - Your two models, wrapped as `ModelDistributionProtocol`.
  - An alert on `unknown`: then nothing was measured.
- **Check that it loads:** `python chapters/ch16/lst-16.2.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-16.2` writes `lst_16_2.py`. Then `from lst_16_2 import KL_DivergenceMonitor`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-16-2-2) and [December 23, 2026](../CHANGELOG.md#entry-16-2).
- **File:** [chapters/ch16/lst-16.2.py](../chapters/ch16/lst-16.2.py) (chapter 16)

## Also good to know

- The comparison covers only the base model's most likely tokens. If the tuned model moves its probability elsewhere, the value stays near 0. Also measure how much probability it keeps on those tokens.
