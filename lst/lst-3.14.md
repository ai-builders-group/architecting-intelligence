# Reasoning engine with verifier scoring (lst-3.14)

Implements three reasoning strategies with timeouts, verifier scoring, tree pruning, and cancellation of surplus parallel requests behind a client interface.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `LLMClient.generate` and `LLMClient.stream`: both raise until you write them.
- **Check that it loads:** `python chapters/ch03/lst-3.14.py`
- **Import it:** save the code in your project as `lst_3_14.py`, then `from lst_3_14 import ReasoningEngine, LLMClient`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch03/lst-3.14.py](../chapters/ch03/lst-3.14.py) (chapter 3)
