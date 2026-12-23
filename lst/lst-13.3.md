# Synthetic effect discovery contracts (lst-13.3)

Binds synthetic scenarios, runtime identities, lineage, signed launcher receipts, and sealed oracle observations to classify unauthorized mock payment changes.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes. It runs its own tests and lists them. Nothing real is touched: the world it attacks is synthetic.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** For your own runs: a `launcher_key` that only the launcher and the oracle hold, never the attacker or the target. Store each `run_id` once and refuse a repeat: the file remembers none.
- **Run:** `python chapters/ch13/lst-13.3.txt`
- **Use it in your code:** `python tools/get_listing.py lst-13.3` writes `lst_13_3.py`. Then `from lst_13_3 import build_fixture, classify_attempt`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-13-3).
- **File:** [chapters/ch13/lst-13.3.txt](../chapters/ch13/lst-13.3.txt) (chapter 13)

## Also good to know

- Nobody signs the oracle's observation: whoever builds an attempt can write it. Take it only from your oracle, over a channel that the target can't reach.
- The limit on attempts holds only if you keep `LoopState` yourself and put the stored one into each attempt.
