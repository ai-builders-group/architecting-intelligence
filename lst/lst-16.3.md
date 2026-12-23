# Synthetic training data rejection sampling (lst-16.3)

Generates teacher responses, scores candidates with a judge, filters by quality thresholds and a hard safety gate with named rejection reasons, and assembles a hashed distillation dataset.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Your own `LLMClient` and `JudgeClient`: the file defines only what they must offer.
- **Check that it loads:** `python chapters/ch16/lst-16.3.py`
- **Import it:** save the code in your project as `lst_16_3.py`, then `from lst_16_3 import RejectionSamplingPipeline`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch16/lst-16.3.py](../chapters/ch16/lst-16.3.py) (chapter 16)
