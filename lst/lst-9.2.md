# Spatial table extraction schemas (lst-9.2)

Defines page, table, cell, and bounding box models with numeric parsing, spatial matching, and total verification methods.

## Known problems

- **9.2** accepts a total that is off by up to 1%: 10,000 on 1,000,000. Lower `tolerance` in both sum checks before you use it for money.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.2.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.2` writes `lst_9_2.py`. Then `from lst_9_2 import PageExtraction, StructuredTable`.
- **File:** [chapters/ch09/lst-9.2.py](../chapters/ch09/lst-9.2.py) (chapter 9)
