# SQL dialect fine-tuning decision example (lst-15.7)

Builds an example SQL dialect decision record with cost estimates, failure risks, monitoring requirements, and deployment constraints.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer. No packages.
- **You add:** The files of [lst-15.5](lst-15.5.md) and [lst-15.6](lst-15.6.md) in the same folder, under their own names: it loads them.
- **Check that it loads:** `python chapters/ch15/lst-15.7.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-15.7` writes `lst_15_7.py`. Then `from lst_15_7 import build_sql_dialect_adr, payback_days_with_retrieval`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-15-4).
- **File:** [chapters/ch15/lst-15.7.py](../chapters/ch15/lst-15.7.py) (chapter 15)

## Also good to know

- `rationale` and `status` are fixed texts: they say accepted and justified whatever the tree returns. Rewrite both when you change the inputs.
