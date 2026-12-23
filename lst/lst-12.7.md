# Typed metric evaluation protocol (lst-12.7)

Defines metric inputs, bound outputs, typed observations, and results with case, protocol, and evidence digests.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** A class for each of your metrics: the file defines only what it must offer.
- **Check that it loads:** `python chapters/ch12/lst-12.7.txt`
- **Import it:** save the code in your project as `lst_12_7.py`, then `from lst_12_7 import Metric, MetricResult`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch12/lst-12.7.txt](../chapters/ch12/lst-12.7.txt) (chapter 12)
