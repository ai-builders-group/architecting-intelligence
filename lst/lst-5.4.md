# Instruction adherence under context pressure (lst-5.4)

Adds token-counted distractor context, calls a model, and records whether its response uses the required citation format.

## Use it

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (Anthropic).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `anthropic`, `numpy` and `pydantic`).
- **Service:** an LLM API key (Anthropic) ([setup notes](../docs/SERVICES.md)).
- **You add:** `ANTHROPIC_API_KEY` in your environment.
- **Import it:** save the code in your project as `lst_5_4.py`, then `from lst_5_4 import benchmark_dilution, run_dilution_test`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch05/lst-5.4.py](../chapters/ch05/lst-5.4.py) (chapter 5)
