# Synthetic training data rejection sampling (lst-16.3)

Generates teacher responses, scores candidates with a judge, filters by quality thresholds and a hard safety gate with named rejection reasons, and assembles a hashed distillation dataset.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - Your own `LLMClient` and `JudgeClient`: the file defines only what they must offer. `score` has to fill `candidate_id` and `prompt_id` without getting them; nothing here reads the two.
  - One call of `distill` for each prompt, and storage after each: it returns only at the end, and if a call fails, everything from that run is lost.
  - With fewer than 10 candidates, a lower `quality_percentile_threshold`: the best of N reaches at most (N-1)/N, so with 9 and the default of 0.90 every prompt is rejected, after you have paid for all calls.
- **Check that it loads:** `python chapters/ch16/lst-16.3.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-16.3` writes `lst_16_3.py`. Then `from lst_16_3 import RejectionSamplingPipeline`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-16-3).
- **File:** [chapters/ch16/lst-16.3.py](../chapters/ch16/lst-16.3.py) (chapter 16)

## Also good to know

- Give every `TrainingPrompt` its own fixed `prompt_id`. The default is random, so a second run changes `record_hash`, and your store takes the same pair twice.
- The teacher stops at 2,048 tokens, and no setting changes that. Let your `LLMClient` raise an error when a reply reaches the limit, or cut-off answers get into the training.
- `dataset_version` and `pipeline_id` aren't in the dataset you get back. Store them with it.
