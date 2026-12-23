# Chunk provenance and version compatibility (lst-9.11)

Records chunking, embedding, and parser versions and checks whether stored chunks match a target configuration.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.11.py` (no output means that it worked)
- **Use it in your code:** `python tools/get_listing.py lst-9.11` writes `lst_9_11.py`. Then `from lst_9_11 import ChunkMetadata`.
- **File:** [chapters/ch09/lst-9.11.py](../chapters/ch09/lst-9.11.py) (chapter 9)

## Also good to know

- `is_compatible_with` doesn't compare `chunking_version`, `embedding_dim`, the summary model or the parser's name. Compare them yourself, or old chunks are never indexed again.
- Pass `parser_lib` if you don't use `pdfplumber`: otherwise that name and its version are recorded.
