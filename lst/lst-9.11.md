# Chunk provenance and version compatibility (lst-9.11)

Records chunking, embedding, and parser versions and checks whether stored chunks match a target configuration.

## Use it

- **On its own:** Yes, but it prints nothing: it defines code to import.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **Check that it loads:** `python chapters/ch09/lst-9.11.py`
- **Import it:** save the code in your project as `lst_9_11.py`, then `from lst_9_11 import ChunkMetadata`.
- **File:** [chapters/ch09/lst-9.11.py](../chapters/ch09/lst-9.11.py) (chapter 9)
