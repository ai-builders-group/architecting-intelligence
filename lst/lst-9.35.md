# Background conversation summary workflow (lst-9.35)

Outlines a Temporal workflow that summarizes stored conversation messages with retries and updates the session summary.

## Known problems

- **9.35** loads messages by ID only: a wrong job can put another tenant's messages into a summary. Let `get_messages_by_ids` filter by `tenant_id` and `session_id` too.
- **9.35** stores whatever comes back: an empty reply deletes the old summary, and a cut-off one replaces it. Keep the old one unless `finish_reason` is `stop` and the reply has text.
- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Use it

First [get the repository](../README.md#get-the-repository). The commands run in its top folder.

- **On its own:** No. It's a sketch to read: parts are missing.
- **Install:** Python 3.12 or newer, then `pip install -r requirements/all.txt` (it needs `openai` and `temporalio`).
- **Service:** an LLM API key (OpenAI) and a Temporal server ([all services](../docs/SERVICES.md)).
- **You add:** `db`, your message store, and the name of your model.
- **Copied it before?** What changed and what to do: [December 23, 2026](../CHANGELOG.md#entry-9-35).
- **File:** [chapters/ch09/lst-9.35.py](../chapters/ch09/lst-9.35.py) (chapter 9)
