# Shared-support KL divergence monitor (lst-16.2)

Computes shared-support KL divergence between model logits with severity classification, inference retries, and a circuit breaker. A failed measurement is `UNKNOWN`, not `NOMINAL`.

- **Chapter:** 16
- **Class:** Runs on its own
- **Needs:** Python 3.12+; `pydantic`, `torch` (`pip install -r requirements/ml.txt`)
- **Run:** `python chapters/ch16/lst-16.2.py`
- **File:** [chapters/ch16/lst-16.2.py](../chapters/ch16/lst-16.2.py)
