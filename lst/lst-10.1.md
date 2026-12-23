# Parent and child retrieval schemas (lst-10.1)

Defines child chunks, parent documents, and retrieval context models with embeddings, provenance, document references, and token counts.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** A `chunk_id` that is the same on every load, built as in [lst-9.22](lst-9.22.md): with random IDs, a second load stores every chunk twice.
- **Check that it loads:** `python chapters/ch10/lst-10.1.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-10.1` writes `lst_10_1.py`. Then `from lst_10_1 import ChildChunk, ParentDocument`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-8).
- **File:** [chapters/ch10/lst-10.1.py](../chapters/ch10/lst-10.1.py) (chapter 10)

## Also good to know

- These models drop `tenant_id` and `acl_groups` without an error. Store both in columns of their own: [lst-10.3](lst-10.3.md) filters by them.
