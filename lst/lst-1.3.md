# Typed result with reliability checks (lst-1.3)

Wraps model data with confidence and reasoning traces, and checks reliability against a threshold and forbidden phrases.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch01/lst-1.3.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-1.3` writes `lst_1_3.py`. Then `from lst_1_3 import StochasticResult`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-1-3).
- **File:** [chapters/ch01/lst-1.3.py](../chapters/ch01/lst-1.3.py) (chapter 1)

## Also good to know

- Only "I'm not sure" with a straight apostrophe is caught. "I am not sure" and a curly apostrophe pass: extend `FORBIDDEN_PHRASES`.
