# Instruction adherence under context pressure (lst-5.4)

Adds token-counted distractor context, calls a model, and records whether its response uses the required citation format.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** It defines code to import and prints nothing. The code works only with an LLM API key (Anthropic).
- **Install:** Python 3.12 or newer, then `pip install -r requirements/llm.txt` (it needs `anthropic`, `numpy` and `pydantic`).
- **Service:** an LLM API key (Anthropic) ([all services](../docs/SERVICES.md)).
- **You add:** `ANTHROPIC_API_KEY` in your environment.
- **Use it in your code:** `python tools/get_listing.py lst-5.4` writes `lst_5_4.py`. Then `from lst_5_4 import benchmark_dilution, run_dilution_test`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-5-4).
- **File:** [chapters/ch05/lst-5.4.py](../chapters/ch05/lst-5.4.py) (chapter 5)
