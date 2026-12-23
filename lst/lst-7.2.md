# Human review admission control (lst-7.2)

Uses a token bucket to admit low confidence escalations only when review capacity is available.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch07/lst-7.2.py`
- **Import it:** save the code in your project as `lst_7_2.py`, then `from lst_7_2 import AdmissionController`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch07/lst-7.2.py](../chapters/ch07/lst-7.2.py) (chapter 7)
