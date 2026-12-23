# Adapter admission and activation receipts (lst-16.8)

Validates adapter authority, evidence, and retained artifacts before activation, recording receipts and fencing failed generations.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:**
  - Your own registry, artifact store, scheduler and telemetry log: the file defines only what they must offer.
  - The check that the tenant may use the selected adapter, the default and each fallback: `admit` doesn't make it.
- **Check that it loads:** `python chapters/ch16/lst-16.8.txt` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-16.8` writes `lst_16_8.py`. Then `from lst_16_8 import AdapterManifest, SelectionReceipt`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-16-8).
- **File:** [chapters/ch16/lst-16.8.txt](../chapters/ch16/lst-16.8.txt) (chapter 16)
