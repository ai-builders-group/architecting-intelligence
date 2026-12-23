# Parent and child retrieval schemas (lst-10.1)

Defines child chunks, parent documents, and retrieval context models with embeddings, provenance, document references, and token counts.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch10/lst-10.1.py`
- **Use it in your code:** `python tools/get_listing.py lst-10.1` writes `lst_10_1.py`. Then `from lst_10_1 import ChildChunk, ParentDocument`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-8).
- **File:** [chapters/ch10/lst-10.1.py](../chapters/ch10/lst-10.1.py) (chapter 10)
