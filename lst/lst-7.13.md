# Human proposal and decision schemas (lst-7.13)

Defines proposal context and human decisions with risk metadata, content hashes, feedback, and optional modifications.

## Known problems

- **7.13** expects a `content_hash`, and nothing here computes it. Decisions are stored under it, so a constant or partial hash lets an old approval release a changed action. Compute it for each proposal, over the tenant, the action, its arguments and the cost. 7.6 shows how it does that for its own proposal.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch07/lst-7.13.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-7.13` writes `lst_7_13.py`. Then `from lst_7_13 import ProposalContext, HumanDecision`.
- **File:** [chapters/ch07/lst-7.13.py](../chapters/ch07/lst-7.13.py) (chapter 7)
