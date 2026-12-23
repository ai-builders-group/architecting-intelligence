# Typed metric evaluation protocol (lst-12.7)

Defines metric inputs, bound outputs, typed observations, and results with case, protocol, and evidence digests.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** A class for each of your metrics: the file defines only what it must offer.
- **Check that it loads:** `python chapters/ch12/lst-12.7.txt` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-12.7` writes `lst_12_7.py`. Then `from lst_12_7 import Metric, MetricResult`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-12-7).
- **File:** [chapters/ch12/lst-12.7.txt](../chapters/ch12/lst-12.7.txt) (chapter 12)
