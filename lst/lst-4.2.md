# Confidence-gated tier routing (lst-4.2)

Selects a predicted tier or fallback based on confidence, emits telemetry, and tracks calibration error from reported outcomes.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **Check that it loads:** `python chapters/ch04/lst-4.2.txt` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-4.2` writes `lst_4_2.py`. Then `from lst_4_2 import TriageRouter, TriageResult`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-4-2).
- **File:** [chapters/ch04/lst-4.2.txt](../chapters/ch04/lst-4.2.txt) (chapter 4)
