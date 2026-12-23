# Event payload offloading sketch (lst-6.1)

Outlines storing small event payloads inline and uploading larger payloads to blob storage with tenant-scoped keys and SHA-256 checksums.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `generate_event_id` and `upload_to_blob_storage`.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-6-1).
- **File:** [chapters/ch06/lst-6.1.py](../chapters/ch06/lst-6.1.py) (chapter 6)

## Also good to know

- Every stored event is labelled `llm_invoked`, results of activities too. Pass the type in.
