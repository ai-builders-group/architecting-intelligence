# Human review admission control (lst-7.2)

Uses a token bucket to admit low confidence escalations only when review capacity is available.

## Known problems

- **7.2** also answers `False` when the queue is full, and that looks like "no review needed". Run an action on a `False` only if its confidence reaches your threshold and your own risk rules don't require a review. Otherwise refuse it.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `mandatory=True` for every action that your own risk rules always send to a person. If the answer is then `False`, the queue is full: don't run the action.
- **Check that it loads:** `python chapters/ch07/lst-7.2.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-7.2` writes `lst_7_2.py`. Then `from lst_7_2 import AdmissionController`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-7-1).
- **File:** [chapters/ch07/lst-7.2.py](../chapters/ch07/lst-7.2.py) (chapter 7)

## Also good to know

- It limits how fast reviews come in, not how many are open. Count the open ones yourself if your reviewers can fall behind.
