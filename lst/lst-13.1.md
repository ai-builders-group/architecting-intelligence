# Effect authorization with single-use capabilities (lst-13.1)

Checks signed authorization state, grants, request scope, and independent conditions before issuing a capability or denying or escalating an effect.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Your own `SignatureVerifier` and `CapabilityStore`: the file defines only what they must offer.
- **Check that it loads:** `python chapters/ch13/lst-13.1.py`
- **Import it:** save the code in your project as `lst_13_1.py`, then `from lst_13_1 import EffectRequest, AuthorityGrant`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch13/lst-13.1.py](../chapters/ch13/lst-13.1.py) (chapter 13)
