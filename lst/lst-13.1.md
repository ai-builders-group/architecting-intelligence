# Effect authorization with single-use capabilities (lst-13.1)

Checks signed authorization state, grants, request scope, and independent conditions before issuing a capability or denying or escalating an effect.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Your own `SignatureVerifier` and `CapabilityStore`: the file defines only what they must offer.
- **Check that it loads:** `python chapters/ch13/lst-13.1.py`
- **Use it in your code:** `python tools/get_listing.py lst-13.1` writes `lst_13_1.py`. Then `from lst_13_1 import EffectRequest, AuthorityGrant`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-10-22).
- **File:** [chapters/ch13/lst-13.1.py](../chapters/ch13/lst-13.1.py) (chapter 13)
