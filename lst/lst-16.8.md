# Adapter admission and activation receipts (lst-16.8)

Validates adapter authority, evidence, and retained artifacts before activation, recording receipts and fencing failed generations.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** Your own registry, artifact store, scheduler and telemetry log: the file defines only what they must offer.
- **Check that it loads:** `python chapters/ch16/lst-16.8.txt`
- **Import it:** save the code in your project as `lst_16_8.py`, then `from lst_16_8 import AdapterManifest, SelectionReceipt`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch16/lst-16.8.txt](../chapters/ch16/lst-16.8.txt) (chapter 16)
