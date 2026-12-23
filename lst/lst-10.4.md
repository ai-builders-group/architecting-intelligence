# Retrieval relevance grader (lst-10.4)

Defines relevance grades and bounded confidence, builds a grading prompt and parses the reply. Raises until you supply the call to your grader model.

## Known problems

- **10.4** has no grader model yet: `_ask_grader` raises until you call one there.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `_ask_grader`, the call to your grader model: it raises until you write it.
- **Check that it loads:** `python chapters/ch10/lst-10.4.py`
- **Import it:** save the code in your project as `lst_10_4.py`, then `from lst_10_4 import grade_retrieval, RelevanceGrade`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch10/lst-10.4.py](../chapters/ch10/lst-10.4.py) (chapter 10)
