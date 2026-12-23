# Shared-support KL divergence monitor (lst-16.2)

Computes shared-support KL divergence between model logits with severity classification, inference retries, and a circuit breaker. A failed measurement is `UNKNOWN`, not `NOMINAL`.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/ml.txt` (it needs `pydantic` and `torch`).
- **You add:** Your two models, wrapped as `ModelDistributionProtocol`.
- **Check that it loads:** `python chapters/ch16/lst-16.2.py`
- **Import it:** save the code in your project as `lst_16_2.py`, then `from lst_16_2 import KL_DivergenceMonitor`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch16/lst-16.2.py](../chapters/ch16/lst-16.2.py) (chapter 16)
