# Retrieval relevance grader (lst-10.4)

Defines relevance grades and bounded confidence, builds a grading prompt and parses the reply. Raises until you supply the call to your grader model.

## Known problems

- **10.4** has no grader model yet: `_ask_grader` raises until you call one there.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `_ask_grader`, the call to your grader model: it raises until you write it.
- **Check that it loads:** `python chapters/ch10/lst-10.4.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-10.4` writes `lst_10_4.py`. Then `from lst_10_4 import grade_retrieval, RelevanceGrade`.
- **Copied it before?** What changed and what to do: [December 23, 2026, second version](../CHANGELOG.md#entry-10-4-2), [December 23, 2026](../CHANGELOG.md#entry-1-8) and [December 23, 2026](../CHANGELOG.md#entry-10-4).
- **File:** [chapters/ch10/lst-10.4.py](../chapters/ch10/lst-10.4.py) (chapter 10)
