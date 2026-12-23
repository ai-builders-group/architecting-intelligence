# Hashed proposals and approval decisions (lst-7.6)

Defines frozen proposal components, computes a content hash, and binds approval decisions to that hash.

## Known problems

- **7.6** leaves `financial_impact`, `approver_ids` and `requested_by` out of `content_hash`: if one of them changes, the old approval stays valid. Add whatever your approval depends on.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** The check that the person who decides is in `approver_ids` and isn't `requested_by`: the file only records both.
- **Check that it loads:** `python chapters/ch07/lst-7.6.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-7.6` writes `lst_7_6.py`. Then `from lst_7_6 import Proposal, ApprovalDecision`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-6).
- **File:** [chapters/ch07/lst-7.6.py](../chapters/ch07/lst-7.6.py) (chapter 7)
