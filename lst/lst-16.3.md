# Synthetic training data rejection sampling (lst-16.3)

Generates teacher responses, scores candidates with a judge, filters by quality thresholds and a hard safety gate with named rejection reasons, and assembles a hashed distillation dataset.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - Your own `LLMClient` and `JudgeClient`: the file defines only what they must offer.
  - Storage for each accepted record: if a call fails, the records so far are lost.
- **Check that it loads:** `python chapters/ch16/lst-16.3.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-16.3` writes `lst_16_3.py`. Then `from lst_16_3 import RejectionSamplingPipeline`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-16-3).
- **File:** [chapters/ch16/lst-16.3.py](../chapters/ch16/lst-16.3.py) (chapter 16)
