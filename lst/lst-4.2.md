# Confidence-gated tier routing (lst-4.2)

Selects a predicted tier or fallback based on confidence, emits telemetry, and tracks calibration error from reported outcomes.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/core.txt` (it needs `pydantic` and `structlog`).
- **Check that it loads:** `python chapters/ch04/lst-4.2.txt`
- **Import it:** save the code in your project as `lst_4_2.py`, then `from lst_4_2 import TriageRouter, TriageResult`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch04/lst-4.2.txt](../chapters/ch04/lst-4.2.txt) (chapter 4)
