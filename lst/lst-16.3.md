# Synthetic training data rejection sampling (lst-16.3)

Generates teacher responses, scores candidates with a judge, filters by quality thresholds and a hard safety gate with named rejection reasons, and assembles a hashed distillation dataset.

- **Chapter:** 16
- **Class:** Runs on its own
- **Needs:** Python 3.12+; `pydantic` (`pip install -r requirements/quickstart.txt`)
- **Run:** `python chapters/ch16/lst-16.3.py`
- **File:** [chapters/ch16/lst-16.3.py](../chapters/ch16/lst-16.3.py)
