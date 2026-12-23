# Typed graph triple writes (lst-10.21)

Builds parameterized Cypher merges for typed entities, relationships, and source chunks, using tenant scoping and a deterministic relationship key.

## Known problems

- **10.21** takes `evidence_hash` from the caller. Compute it in your own code from the chunk's text, and never ask the model for it: a model invents a value, and another one on a retry, so every edge is written twice. The same goes for `source_hash` in Listing 10-19 of the book.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** The connection to your graph database.
- **Check that it loads:** `python chapters/ch10/lst-10.21.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-10.21` writes `lst_10_21.py`. Then `from lst_10_21 import TripleWrite`.
- **File:** [chapters/ch10/lst-10.21.py](../chapters/ch10/lst-10.21.py) (chapter 10)

## Also good to know

- The same ID with another label becomes a second node. Decide on one label for each entity before you write.
