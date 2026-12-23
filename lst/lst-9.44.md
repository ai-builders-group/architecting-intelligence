# Archived conversation retrieval with temporal context (lst-9.44)

Archives messages in Chroma and retrieves nearby conversation messages as temporarily pinned envelopes around semantic matches.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It needs the code of [lst-9.43](lst-9.43.md) above it in the same file. The command below puts them together.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `chromadb`, `numpy`, `openai` and `pydantic`).
- **Service:** an LLM API key (OpenAI) ([all services](../docs/SERVICES.md)).
- **You add:**
  - A `path` to a folder that survives a restart.
  - `tenant_id` and `user_id` from the signed-in session, never from the request.
  - If you delete originals: only those whose IDs `page_out` returns. It skips messages without an embedding.
  - A new ID for every edited message: an ID that is already archived keeps its old text, and `page_out` returns it all the same, so deleting the original loses the edit.
  - A way to delete archived messages when a person asks for it: the file has none.
- **Use it in your code:** `python tools/get_listing.py lst-9.44` writes `lst_9_44.py`. Then `from lst_9_44 import VirtualMemoryPinned, assemble_retrieved_context`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-44).
- **File:** [chapters/ch09/lst-9.44.py](../chapters/ch09/lst-9.44.py) (chapter 9)
