# Reasoning engine with verifier scoring (lst-3.14)

Implements three reasoning strategies with timeouts, verifier scoring, tree pruning, and cancellation of surplus parallel requests behind a client interface.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - `LLMClient.generate` and `LLMClient.stream`: both raise until you write them.
  - A check for the answer `[ERROR] No valid candidate.`: a rejected answer comes back this way, not as an exception.
- **Check that it loads:** `python chapters/ch03/lst-3.14.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-3.14` writes `lst_3_14.py`. Then `from lst_3_14 import ReasoningEngine, LLMClient`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-3-13).
- **File:** [chapters/ch03/lst-3.14.py](../chapters/ch03/lst-3.14.py) (chapter 3)

## Also good to know

- A timeout comes back as an answer too, one that begins with `[TIMEOUT]`: check `timed_out` as well.
- The default `max_thoughts=4` leaves the tree three roots and one child. Three full levels with three branches need 39.
