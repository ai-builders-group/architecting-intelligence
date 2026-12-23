# Event payload offloading sketch (lst-6.1)

Outlines storing small event payloads inline and uploading larger payloads to blob storage with tenant-scoped keys and SHA-256 checksums.

## Use it

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/quickstart.txt` (it needs `pydantic`).
- **You add:** `generate_event_id` and `upload_to_blob_storage`.
- **Copied it before?** The [changelog](../CHANGELOG.md) says what changed and what to do.
- **File:** [chapters/ch06/lst-6.1.py](../chapters/ch06/lst-6.1.py) (chapter 6)
