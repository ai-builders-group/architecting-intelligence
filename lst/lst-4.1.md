# Model resource and routing schemas (lst-4.1)

Defines validated model resource profiles and routing decisions with tiers, token costs, latency, capabilities, confidence, and metadata.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch04/lst-4.1.txt` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-4.1` writes `lst_4_1.py`. Then `from lst_4_1 import RoutingDecision, CognitiveResource`.
- **File:** [chapters/ch04/lst-4.1.txt](../chapters/ch04/lst-4.1.txt) (chapter 4)
