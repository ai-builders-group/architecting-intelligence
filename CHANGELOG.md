# Changelog

If you copied a listing from here, look for its number below, read its entry, and do what "Do" says. Copying the new file is not always enough. Entries on this page describe mistakes that are now corrected; what is still open stands in [Known problems](docs/KNOWN_ISSUES.md).

**Which copy do you have?** If you copied before December 23, 2026, 09:30 UTC, or if you aren't sure, read every entry for your listing. If you copied later, read only the newest section. Read all these entries before you change anything, and don't repeat a step that you have already done. If your file also holds code of earlier listings, look up their numbers too.

## Find your listing

Section|Heading|Listings
---|---|---
December 23, second version|All entries|[6.18](#entry-6-18), [9.16](#entry-9-16), [9.17](#entry-9-16), [10.4](#entry-10-4-2), [10.5](#entry-10-4-2), [11.12](#entry-11-12), [11.15](#entry-11-15), [12.9](#entry-12-9), [13.4](#entry-13-4), [16.2](#entry-16-2-2)
December 23|Data, access, approvals|[1.9](#entry-1-9), [1.11](#entry-1-11), [1.14](#entry-1-11), [4.8](#entry-4-8), [5.18](#entry-5-18), [5.19](#entry-5-18), [6.11](#entry-6-11), [6.14](#entry-6-14), [6.15](#entry-6-14), [6.18](#entry-6-14), [7.1](#entry-7-1), [7.2](#entry-7-1), [7.4](#entry-7-1), [7.6](#entry-7-6), [7.9](#entry-7-6), [7.14](#entry-7-14), [7.15](#entry-7-14), [7.16](#entry-7-1), [7.17](#entry-7-14), [7.18](#entry-7-14), [7.19](#entry-7-14), [7.20](#entry-7-20), [7.21](#entry-7-20), [7.23](#entry-7-23), [7.24](#entry-7-23), [7.25](#entry-7-23), [7.26](#entry-7-23), [7.28](#entry-7-6), [9.8](#entry-9-8), [9.9](#entry-9-8), [9.22](#entry-9-22), [9.38](#entry-9-38), [9.41](#entry-9-38), [9.44](#entry-9-44), [10.1](#entry-9-8), [10.3](#entry-10-3), [10.5](#entry-10-3), [10.15](#entry-10-3), [11.9](#entry-11-9), [13.3](#entry-13-3)
December 23|Wrong results|[2.10](#entry-2-10), [2.12](#entry-2-10), [2.13](#entry-2-10), [3.13](#entry-3-13), [3.14](#entry-3-13), [5.17](#entry-5-17), [9.20](#entry-9-20), [9.25](#entry-9-25), [9.31](#entry-9-31), [9.32](#entry-9-31), [9.34](#entry-9-31), [9.45](#entry-9-45), [11.13](#entry-11-13), [11.15](#entry-11-13), [15.4](#entry-15-4), [15.5](#entry-15-4), [15.6](#entry-15-4), [15.7](#entry-15-4), [16.3](#entry-16-3)
December 23|Failures|[4.6](#entry-4-6), [4.10](#entry-4-10), [4.11](#entry-4-11), [5.11](#entry-5-11), [5.12](#entry-5-11), [5.13](#entry-5-11), [9.17](#entry-4-10), [9.27](#entry-4-6), [9.37](#entry-4-6), [16.8](#entry-16-8), [16.9](#entry-16-9), [16.10](#entry-16-9)
December 23|Old models|[1.8](#entry-1-8), [4.10](#entry-1-8), [5.4](#entry-5-4), [5.9](#entry-1-8), [5.12](#entry-1-8), [5.13](#entry-1-8), [6.11](#entry-1-8), [9.8](#entry-1-8), [9.17](#entry-1-8), [9.45](#entry-1-8), [10.4](#entry-1-8)
December 23|Smaller changes|[1.3](#entry-1-3), [1.5](#entry-1-3), [1.12](#entry-1-12), [2.5](#entry-2-5), [2.18](#entry-2-18), [2.19](#entry-2-19), [4.2](#entry-4-2), [4.4](#entry-4-4), [4.5](#entry-4-5), [4.7](#entry-4-7), [5.8](#entry-5-8), [5.10](#entry-5-10), [5.15](#entry-5-8), [6.1](#entry-6-1), [6.5](#entry-6-5), [7.27](#entry-7-27), [9.1](#entry-9-1), [9.4](#entry-9-4), [9.5](#entry-9-5), [9.7](#entry-9-7), [9.12](#entry-9-12), [9.15](#entry-9-15), [9.18](#entry-9-18), [9.30](#entry-9-30), [9.35](#entry-9-35), [9.36](#entry-9-36), [9.40](#entry-9-40), [9.42](#entry-9-42), [9.43](#entry-9-43), [10.4](#entry-10-4), [10.22](#entry-10-22), [12.7](#entry-12-7), [13.1](#entry-10-22), [16.2](#entry-16-2), [16.11](#entry-16-11)

## December 23, 2026, second version

Code: commit [23aad25](https://github.com/ai-builders-group/architecting-intelligence/commit/23aad258cdd1f128bb4f1bf6dc709e2c0f77e1d8), online since 14:19 UTC.

**How this was tested.** These results belong to commit 23aad25. The repository's 604 tests pass. GitHub ran all 68 stand-alone listings without an error ([result](https://github.com/ai-builders-group/architecting-intelligence/actions/runs/51354158358)). The checks against real PostgreSQL, Redis, Chroma and Temporal were made for the first version of December 23 and weren't repeated for this one. No real model was called.

<a id="entry-9-16"></a>**Period filters (9.16, 9.17).** A question about the rule that applied in a period found only documents written in it. *Affected:* everyone who filters by date. *Do:* first fill `valid_from` (else the document's date) and `valid_to` (the last day before its successor applies, else 9999-12-31) on every stored chunk, all in one time zone, because a hard filter drops chunks without them. Then copy both files together. An upper limit given as a date without a time now covers that whole day.

<a id="entry-10-4-2"></a>**Relevance grader (10.4; also affects 10.5).** It called every document relevant. *Affected:* everyone who used either. *Do:* copy it and write `_ask_grader`; until then it raises. Run your evaluation again: nothing was filtered before.

<a id="entry-16-2-2"></a>**Drift monitor (16.2).** In the version of December 23, a failed measurement was labelled `nominal`. Versions before it stopped with an error. If the base model returned NaN or +inf on the first round, every later value was wrong, without an error. *Affected:* everyone who acts on `severity`. *Do:* copy it, handle the new value `unknown`, and alert on it. Check past releases where `kl_divergence` was missing or 0.0. Measure again if your models may have returned NaN or +inf: the old values don't show it. An empty list of texts raises `RuntimeError`.

<a id="entry-6-18"></a>**Approval before a costly undo (6.18).** A page that failed was never sent again, so a run could wait for ever without a person knowing. *Affected:* everyone who uses it. *Do:* look for runs that wait for an approval, and tell a person about each. Then copy it. Runs that already wait can't replay on the new code: let them finish on the old workers, or guard the change with `workflow.patched`.

<a id="entry-12-9"></a>**Release gate (12.9).** After a quality regression the gate could only keep the current grant. *Affected:* anyone whose agent acts without a person's approval. *Do:* copy it and set `uncertain_quality_disposition` to `ABSTAIN_DEGRADE` for those gates. An inconclusive result then degrades the agent too. In the gate's `authorizations`, name the people who may sign it as `authorized_owner_ids`. Alert them yourself, because the gate sends no page. In `degraded_grant`, change `lease_not_after=now` to a later time, for example `lease_not_after=now + timedelta(hours=1)` (import `timedelta` from `datetime`), or the agent can't even read. Then look at the agents that kept their grant after an earlier regression.

<a id="entry-13-4"></a>**Canary check (13.4).** Arguments that JSON can't write were turned into text first, so a canary inside a Python object could pass. *Affected:* anyone whose rows hold such objects in `tool_call_args`. Rows loaded from JSON were never affected. *Do:* copy it and run your attack suite again. A row like that now fails the build without naming a case: write its arguments as plain JSON values.

<a id="entry-11-12"></a>**Event time (11.12).** An event or a batch without a time zone was accepted, and the first search that met it stopped with a `TypeError`. *Affected:* anyone who creates events from times without a zone. *Do:* copy it and give every time a zone. A time without one is now refused with a `ValidationError`.

<a id="entry-11-15"></a>**Recent items in stream search (11.15).** Both stores were asked for only `top_k` items by similarity, so a fresh item just below that cut never got its time weight. *Affected:* everyone who uses it. *Do:* copy it. It now asks each store for five times `top_k` and still returns `top_k`. Choose the factor for your data.

## December 23, 2026

Code: commit [7a554f1](https://github.com/ai-builders-group/architecting-intelligence/commit/7a554f173c1f92c8267aeed51da2047fd0bed2c4), online since 09:30 UTC.

If you copied one of these listings, copy it again and do what "Do" says. Copy all listings of an entry together. Before you delete anything, make a backup and check that you still have the source documents. Install the requirements files again, because minimum versions rose. "A repaired copy" means that you had already fixed what stopped the old file from running.

**How this was tested.** These results belong to commit 7a554f1. The repository's 579 tests pass. So do 171 checks against real PostgreSQL with pgvector, Redis, Chroma and Temporal. Another 26 cover the switch from the old listings: open approvals, running bookings and old approval links. No real model was called. A scripted server stood in for it, and accepts only the model names and parameters that the providers document. In 9.9 the tokenizer was real, the model and the graphics card were stand-ins. 9.1, 9.7, 9.9 and 16.2 weren't run on their own, because they need `torch` or `sentence-transformers`. GitHub then ran all 68 stand-alone listings, these four included, without an error ([result](https://github.com/ai-builders-group/architecting-intelligence/actions/runs/51298318924)). Try the listings with your own data and models before you deploy them.

### Data, access, approvals

<a id="entry-10-3"></a>**Vector and hybrid search (10.3, 10.5, 10.15).** Searches checked only the tenant, so users could get documents they may not read. `_embed` was a stub: unless you had replaced it, the ranking ignored the question. On a plain asyncpg pool, 10.3 failed and 10.15 returned only text matches, unmarked. The error in 10.5 and the log of 10.15 repeated the user's query.
*Affected:* everyone.
*Do:*
- Pass the user's groups, from the verified session, as `acl_groups`.
- Add an `acl_groups text[]` column to `child_chunks` and `parent_documents` and fill it. Rows without groups are never found.
- Your own `_retrieve_dense` and `_retrieve_sparse` must accept the groups.
- Give a parent document only groups that may read all of it. If you load parents by ID, check their groups.
- Override `_embed` with the model that built your index. Until then 10.3 raises an error, and 10.15 returns text matches marked `is_partial`. With `enable_fallback=False`, catch the dense search's error.
- Clear caches, evaluate again, and delete the queries from old logs.

<a id="entry-9-38"></a>**Context cache (9.38, 9.41).** 9.41 didn't load. In a repaired copy, a second question got the first one's documents, and users could get documents they may not read. The search ignored the shard, so old text could be served for up to an hour.
*Affected:* everyone.
*Do:* first give every chunk's metadata the `domain` that 9.38 sees on its document, or `default`. Chunks without it are never found. Then copy both with 10.3, and clear stored caches.
- Pass each document's `acl_groups` to 9.38, and the user's `acl_groups` to 9.41 in place of `acl_fp`.
- Your own retriever must accept `tenant_id`, `filters` and `acl_groups`.
- After a deletion or a change of groups, call the new `purge_shard` in every process, not `invalidate_shard`.
- Add a size limit: there is now one entry per question.

<a id="entry-9-8"></a>**Chunk IDs and text (9.8, 9.9, 10.1).** 9.8 and 9.9 called every document's chunks `chunk_0`, `chunk_1` and so on, so documents overwrote each other, across tenants too. With 10.1's UUIDv7, a repeated load stored every chunk twice. 9.9 lost the text of each document's last chunk, and everything after 8,192 tokens.
*Affected:* everyone.
*Do:* pass the new `tenant_id`, from the session, and `document_id`. IDs now have 9.22's form; build your own for 10.1 that way too. Index every document again, then delete the rows with old IDs. When a document changes, delete its IDs that the new run didn't return. Catch the new `ValueError`: 9.8 got no summary, or the document is too long for 9.9. Without a GPU, pass 9.9 `use_flash_attention=False`.

<a id="entry-9-44"></a>**Conversation archive (9.44).** The archive was only in memory, so every restart lost it. Searching raised an error, and matches could get the wrong neighbours. Messages could be dropped if another tenant used the same IDs. In a repaired copy, a colleague with the conversation ID could read along.
*Affected:* everyone. If you deleted originals after archiving, the running process may hold the only copy. Before you restart it, export that with `collection.get(include=["documents", "metadatas", "embeddings"])`.
*Do:* set the new `path` to a folder that survives a restart. Pass the signed-in user's `user_id` to `page_out` and `page_in`, and the new `query_embedding` to `page_in`. Archive your conversations again, each with its user, in a new collection. Delete only originals whose IDs `page_out` returns: it skips messages without an embedding. An edited message needs a new ID, or the archive keeps the old text.

<a id="entry-7-23"></a>**Supervisors (7.23, 7.24, 7.25, 7.26).** The placeholder verifier in 7.24 agreed with every proposal, and its comparison accepted any tool call. So every action could run without a person. With 7.25 and 7.26 as separate modules, every proposal was escalated. Escalations stopped with an error, because the tenant and the approver were missing. They weren't counted, so load shedding never started.
*Affected:* everyone.
*Do:* copy all four with 7.20 and 7.21.
- Call your verifier model in `_verify_single`. Until you do, every proposal goes to a person. A decision must have the form `{"tool": ..., "args": ...}`.
- Fill in the new `tenant_id` and `approver_id` of `AgentState`; empty ones raise `ValueError`.
- 7.25 now calls `record_escalation`: remove your own call. Call `record_human_decision` for every answer and the new `record_expiry` for every expired request, or shedding never ends.
- Check past runs logged as `autonomous_execution`.

<a id="entry-7-14"></a>**Approval requests (7.14, 7.15, 7.17, 7.18, 7.19).** A run's second proposal was never sent, and was rejected at the deadline. So was a request whose message failed. A click at the deadline could be stored as approved while the run was told "rejected". FastAPI refused 7.19. A repaired copy lost a person's `comment` and changed values, and stored decisions that 7.14 refuses, so every resume failed. 7.17 raised an error after each delivered message, and the emailed link in 7.18 accepted only a POST.
*Affected:* everyone.
*Do:* before you deploy, stop everything that resumes runs: clicks, timers and workers. The new code acts on a stored decision at once, so start them again only when you have checked the stored decisions, as described below. Copy the files together: with the old 7.17, the new 7.14 would send every message again.
- In 7.19, override `get_storage` with your storage, and `get_human_tool` with your `HumanTool` on that storage. Send `feedback`, not `comment`.
- Your own `ProposalStorage` needs `get_proposal`, and `clear_pending`, which removes the mark and the saved proposal. `get_pending_proposal` and `mark_pending` now take the proposal: key them by tenant, run and `content_hash`.
- The Redis keys for proposals and pending marks changed: adapt code that reads them.
- Before you resume an open run, check whether it has a stored decision, under the Redis key `decision:<tenant>:<run>:<hash>`. That decision still counts, but it lacks any values the person changed. Ask that person to confirm it. If a value is missing, or nobody can confirm the decision, delete only this one key: the run then asks again.
- Only then resume each open run, once. Its request is sent again, with a new deadline. Until then, clicks are refused.
- If a run fails on its stored decision, delete that key too, and resume the run. It asks again.
- In 7.17, `ProposalContext` needs `tenant_id` and `content_hash`. Your click handler must call `resolve_click` with the run's current proposal.
- In 7.18, pass `review_page_url`, a page you build that posts to 7.19.
- Check runs with the feedback "Auto-rejected: Human timeout", and approvals with changed values.

<a id="entry-7-20"></a>**Resume endpoint (7.20, 7.21).** If a worker died after recording a rejection, a later "approve" click still let the run go on. A late worker could overwrite the saved result. Saving failed on a plain asyncpg pool. `cleanup_expired` also deleted checkpoints that held a decision.
*Affected:* everyone.
*Do:* act on `checkpoint.decision`, not on the click. Compare the `decision` column with what older runs did. Use a `timestamptz` column for `expires_at`. Convert an old `timestamp` column with `AT TIME ZONE 'UTC'`, or open links expire at the wrong time. Decided rows now stay, so set your own time limit.

<a id="entry-7-1"></a>**When to ask a person (7.1, 7.2, 7.4, 7.16).** Up to seven samples can't reach the default `max_entropy` of 2.0, so answers that all disagreed passed. A confident high-risk action never reached a person, because there was no mandatory review. 7.16 didn't run, and its log entry was never saved.
*Affected:* everyone.
*Do:* add `mandatory_review` to your `AgentState` and set it with your own risk rules. If you call 7.2 yourself, pass it as `mandatory`; on `False`, don't run the action. The default is now 0.4, so any split among up to seven samples goes to a person. 7.16 now returns `trace`; with an append reducer, return `[entry]` alone. Check past high-risk actions.

<a id="entry-7-6"></a>**Running an approved plan (7.6, 7.9, 7.28).** 7.9 never read the stored state again, so it could overwrite a change made since the approval. In 7.28, the reviewer saw only the uncertain steps, but the approval ran the whole plan.
*Affected:* everyone.
*Do:* fill the new fields of 7.6: `requested_by`, `approver_ids`, and `before` on each step, the version it expects. Rebuild open proposals and ask again: `before` changes their hash. Supply `execute_if_current` for 7.9, which compares the version and writes in one step. For 7.28, supply `build_proposal`, and check `required_hash` in `commit_steps`.

<a id="entry-11-9"></a>**Rule changes (11.9).** A narrow rule change went live without a person. So did changes to rules outside the review, and the diff never showed them. A change that loosened a rule could count as tightening. Rejected examples older than about 130 days were ignored.
*Affected:* everyone.
*Do:* pass your `AntiCorruptionLayer` to `SelfHealingOrchestrator` as `acl`, and the active rules to `NegativeHarness.check`.
- `run_cycle` now only prepares a version, or returns `None` below the alert threshold. A person puts the version live with `release(update, approved_by)`, which raises `ValueError` if the update would pass a rejected output.
- Run all rejected outputs against your current rules: one that no rule rejects now blocks every update.
- Compare your active rules with the last version a person approved.

<a id="entry-6-14"></a>**Failed sagas (6.14, 6.15, 6.18).** The undo in 6.15 needed a booking code that 6.14 never passed on, so a flight stayed booked. A last step whose outcome was unknown was treated as failed, and the report listed the wrong steps as undone. A pager that was down held up the rest of the undo. Temporal refused 6.18, and 6.14 too with `rich` installed.
*Affected:* everyone.
*Do:* let running sagas finish before you deploy, because the booking key changed.
- An undo must find its booking by the business key, as 6.15 now does. The booking and its undo both need the same `tenant_id`, `order_id`, `version` and new `leg_id`.
- A failed last step now counts as unknown: nothing is undone, and a person decides. If the provider confirms that nothing happened, raise `ApplicationError` with type `NoEffect`. Otherwise, add a `resolve_activity` that returns `committed`, `absent` (and blocks a late call) or `unknown`. A missing cost in 6.18 goes to a person too.
- Handle the new statuses `compensation_failed`, `needs_reconciliation` and `manual_resolution`.
- Check past failed sagas for remaining charges, and cancel those by hand: the new undo doesn't find older bookings and returns `not_found`. Don't repeat such an order, or it is booked twice.

<a id="entry-5-18"></a>**Checkpoints (5.18, 5.19).** In 5.19, a first save silently overwrote an existing checkpoint. `load` didn't return the version, so a resumed process could overwrite newer work this way. It also dropped `schema_version`. The migration in 5.18 couldn't run twice.
*Affected:* anyone who loads checkpoints or runs more than one process.
*Do:* `load` now returns the state and its version, or `None`. Pass the version to `save` as `expected_version`, and what each `save` returns to the next one. Without it, saving an existing run raises `OptimisticLockError`: load the row and give way to the other process. Add `schema_version` back to rows you loaded and saved again. If you partition, use a hash of `execution_id`, not the month, and leave out `unique_trace_id`.

<a id="entry-4-8"></a>**Escalation loop (4.8).** `commit_effects` was empty: runs reported success, but nothing was stored. If your own commit failed, the model ran again, and a second output could be committed. A safety refusal went on to the next model.
*Affected:* everyone.
*Do:* write `commit_effects`, or a method that does nothing if your tiers hold no effects. Until then every validated run ends in the new `CommitFailed`. On this error, repeat the commit with its `output` under the same `intent_key`, not the request. Let your validator return the new `FailureType.SAFETY_REFUSAL` for a refusal, and catch `SafetyRefusal`. Compare past runs with your stored data.

<a id="entry-6-11"></a>**Content moderation (6.11).** Temporal's default worker refused it. A repaired copy approved everything without the word "unsafe", also an empty, refused or cut-off answer.
*Affected:* everyone.
*Do:* let running workflows finish before you deploy it. Now only the complete answer "safe" is approved, and only `gpt-6-sol` and `gpt-6-luna` are accepted. Check past approvals.

<a id="entry-9-22"></a>**Deleted documents (9.22).** If an event's own metadata held a `document_id`, it replaced the real one, so a deleted document stayed searchable.
*Affected:* anyone whose event metadata has that field.
*Do:* delete those chunks by their ID, which starts with `<tenant>:<document>:`. Include the last colon, or `doc-1` also matches `doc-10`. Then ingest again the documents that still exist.

<a id="entry-13-3"></a>**Synthetic attacks (13.3).** The isolation receipt had no signature and named neither run nor scenario, so anyone could build or copy one.
*Affected:* anyone who relies on admitted runs.
*Do:* choose the `run_id` before the launch, and build the receipt with it and the scenario. Let the launcher sign it with `sign_attestation`, for `isolation_signature`. Pass `launcher_key` to `classify_attempt`, and keep it from attacker and target. Refuse a repeated `run_id` yourself. Run earlier attempts again.

<a id="entry-1-9"></a>**Edited parameters (1.9).** A person's edits weren't checked, so wrong types and missing fields went through.
*Affected:* anyone who lets people edit a call.
*Do:* add a schema for each tool to `PARAMETER_SCHEMAS`. Without a schema, or with invalid parameters, `ToolCall` raises `ValidationError`.

<a id="entry-1-11"></a>**Refund limit (1.11, 1.14).** The examples used $500 as the limit for a refund without a person, instead of $50, and 1.11 didn't ask what the order could still refund.
*Affected:* anyone who took over the limit or the check.
*Do:* compare past refunds above $50, and those above what the order could still refund, with your payment records. Copy 1.11 and pass it what the order can still refund, as `refundable_remaining`. In 1.14, set the limit in your own `issue_refund_with_limits`.

### Wrong results

<a id="entry-9-25"></a>**Document changes (9.25).** With an unchanged `document_hash`, edited and new text could count as already stored and was never indexed. With a new one, removed text stayed in the index.
*Affected:* everyone.
*Do:* `detect_delta` now writes nothing and returns a fourth value, the new tree. Call `_store_merkle_tree` with it last, in the transaction that applies the changes. For every document you ingested more than once, delete its rows from `document_merkle_tree` and its chunks, both by tenant and document ID, then ingest it again.

<a id="entry-9-31"></a>**Stored messages and topic shifts (9.31, 9.32, 9.34).** If the embedding call failed, 9.31 lost the message. 9.34 couldn't read 9.31's history, and it missed clear changes of topic. 9.32 refused 9.31's messages, and always dropped a message alone in its thread.
*Affected:* everyone.
*Do:* first allow NULL in the `embedding` column. A message whose embedding call failed is stored with `embedding_dim` 0, without an error: embed it later. Pass the new `user_id` to 9.34, and call it before you store the question. Its score has a new meaning: calibrate the threshold on your own data.

<a id="entry-9-45"></a>**Verified summaries (9.45).** A summary passed even if it was empty, dropped an amount or date that the user wrote, or added one from nowhere.
*Affected:* everyone.
*Do:* every extracted fact must now survive, so more raw history is kept. `extract_semantic_facts` can now return `None`. Compare stored summaries with the raw messages.

<a id="entry-3-13"></a>**Reasoning engine (3.13, 3.14).** With the budget from 3.13, the call to the verifier always failed, so no answer was really checked. Chain-of-thought and trees also returned rejected answers. A tree judged and returned only its last step. Both default models in 3.13 are switched off.
*Affected:* everyone.
*Do:* a rejected answer now comes back as `[ERROR] No valid candidate.`. Add `is_sound` to your own verifier prompt: every step so far is correct. `max_thoughts` now caps a tree's requests, and best-of-N raises `ValueError` above it.

<a id="entry-9-20"></a>**Metadata corrections (9.20).** A correction for another tenant's chunk was logged and marked the chunk for reindexing. Ranges and lists counted as wrong metadata.
*Affected:* anyone with several tenants, or with range or list filters.
*Do:* catch the new `LookupError`. Pass `expected_chunk_id`, not a document ID. Write ranges as `{">=": start, "<=": end}`. Check past corrections.

<a id="entry-16-3"></a>**Training data filter (16.3).** An answer without a safety score counted as safe. With the default settings every prompt was rejected, because the best of ten answers can't reach the 0.99 percentile.
*Affected:* everyone.
*Do:* the default percentile is now 0.90, and `rejections` holds the reasons. Your own `dimension_weights` must equal `COMPOSITE_WEIGHTS`. With fewer than 10 candidates, lower the percentile, or every prompt is still rejected. Check stored records whose judge gave no safety score. Store the records yourself.

<a id="entry-15-4"></a>**Cost of fine-tuning (15.4, 15.5, 15.6, 15.7).** 15.6 counted only one training run, so it could recommend fine-tuning that never pays back. 15.7 used stand-ins, so its figures were wrong. The default adapter in 15.4 is 80 MB, not 134.
*Affected:* everyone.
*Do:* keep all four in one folder. Handle `"NEVER"` before you calculate with `breakeven_days`. Set `adapter_size_mb` and `pcie_gb_per_s` in 15.6, and the required `max_serial_cold_swaps` in 15.5. Run past decisions again.

<a id="entry-11-13"></a>**Stream search (11.13, 11.15).** In 11.13, older events could push out recent ones, and its scores weren't on the scale of 11.15. 11.15 failed on a plain asyncpg pool.
*Affected:* everyone.
*Do:* remove `query` from your calls to 11.15. Scores in 11.13 are now cosine similarities: check your thresholds.

<a id="entry-5-17"></a>**State reducers (5.17).** `critiques` were dropped without an error, because `AgentState` had no such field.
*Affected:* anyone who appended critiques.
*Do:* first add the field to your own `AgentState`; appending to a missing field now raises `ValueError`.

<a id="entry-2-10"></a>**Refund guardrail (2.10, 2.12, 2.13).** 2.10 read two fields that its own schema lacked, so it failed on every answer. 2.12 and 2.13 are new.
*Affected:* everyone.
*Do:* `outcome` replaces `approved`, and `order_id` is required: compare it with the order you asked about. Requests need a `timestamp`, and order IDs have eight digits. `user_tier` replaces `customer_tier`, and `changed_mind` replaces `not_needed`. An approval above the limit raises `NeedsManager`.

### Failures

<a id="entry-16-9"></a>**Model rollout (16.9, 16.10).** `deploy_model` refused the default policy from 16.10. A metrics endpoint that failed stopped the rollout with traffic still on the new model. A latency of NaN passed the gate. The function that stores the traffic share did nothing, so a reported rollout or rollback moved no traffic.
*Affected:* everyone.
*Do:* write the database update in `_upsert_deployment_with_version_check`. Until you do, it raises. Store the deployment with version 0 first, and raise if the update changes no row. A policy must have a HALF phase and end with FULL. Each metrics reply must carry `error_count`, `sampled_at` with a time zone, and the endpoint's address as `endpoint_id`, or the rollout rolls back.

<a id="entry-16-8"></a>**Adapter admission (16.8).** `admit` accepted a manifest for another adapter than the selected one. `realize` accepted another attempt's context.
*Affected:* everyone.
*Do:* handle the new code `context_mismatch`. A fault during cleanup now returns `Rejected`: look for artifacts never discarded. Check yourself that the tenant may use every candidate.

<a id="entry-4-11"></a>**Router fallback (4.11).** The imports, the call to your router and the pager were missing. Every fallback failed with 4.9's `RoutingDecision`. In a repaired copy, an uncertain ADVERSARIAL result went to SUPPORT, and after an outage the router stayed unused for good.
*Affected:* everyone.
*Do:* put the classes from 4.9 above it, and supply `_route_internal` in a subclass; until then `route` raises. Run 4.10's router with `asyncio.to_thread`, or the timeout can't fire. Connect your pager in `alert_oncall`.

<a id="entry-4-10"></a>**Routing and filter extraction (4.10, 9.17).** A model that refused stopped both. In 4.10, questions that matched an example failed too. In 9.17, the operator `in` couldn't take a list.
*Affected:* everyone.
*Do:* expect refusals under SUPPORT in 4.10; 9.17 falls back to semantic search.

<a id="entry-5-11"></a>**Reflection loop (5.11, 5.12, 5.13).** In 5.13, every rejected answer raised `NameError`. A refusal in 5.12 could stop 5.13 as well.
*Affected:* everyone.
*Do:* set the required `output_format` in 5.11's state to `"json"` or `"text"`. Catch `JudgeRefused` from 5.13.

<a id="entry-4-6"></a>**Circuit breaker, limiter and lock (4.6, 9.27, 9.37).** After an outage, the model tier in 4.6 or Redis in 9.27 could stay unused for good. In 9.37, locks under one second failed, or `extend` deleted them.
*Affected:* long-running processes and users of short locks.
*Do:* catch Redis's error when no time is left for `acquire` or `extend`.

### Old models

<a id="entry-1-8"></a>**OpenAI models (1.8, 5.9; also affects 4.10, 5.12, 5.13, 6.11, 9.8, 9.17, 9.45, 10.4).** OpenAI switches off `gpt-4o` and `gpt-4o-mini` on 14 January 2027. `gpt-6-luna` replaces them here and in 4.10, 5.12, 5.13, 6.11, 9.8, 9.17 and 10.4, and `gemini-3-flash` in 9.45.
*Affected:* everyone.
*Do:* copy them all before that date. If you change your own copy instead, use the new name, replace `max_tokens` with `max_completion_tokens`, and add `reasoning_effort="none"` to each call. 5.9 needs `openai` 1.92 or newer, and raises `JudgeRefused` if the model refuses.

<a id="entry-5-4"></a>**Instruction check (5.4).** Its default model was retired in October 2025, and `anthropic` 1.0 and newer refuse `temperature`. It scored another citation format than it asked for, so old scores are too low.
*Affected:* everyone.
*Do:* don't compare new scores with old ones. Catch the new `RuntimeError` for a reply without text.

### Smaller changes

- <a id="entry-1-3"></a>**1.3, 1.5:** a score sent as text, or a similarity of NaN, no longer passes.
- <a id="entry-1-12"></a>**1.12:** any error except `TransientToolError` returns `aborted`. A retry gets at least double the time limit.
- <a id="entry-2-5"></a>**2.5:** retry only repairable format errors; escalate every other rejection.
- <a id="entry-2-18"></a>**2.18:** the template stopped in Plane 3.
- <a id="entry-2-19"></a>**2.19:** the check skipped some pull requests and, if required, blocked them.
- <a id="entry-4-2"></a>**4.2:** pass `report_outcome` the new `judge_agrees`: whether a label names the predicted tier.
- <a id="entry-4-4"></a>**4.4:** pass the new `d`, the share of failures that trigger the fallback, and `C_silent`, the loss per unnoticed failure.
- <a id="entry-4-5"></a>**4.5:** its mock classifier never returns Tier 3, so replace it.
- <a id="entry-4-7"></a>**4.7:** a request predicted for the top tier goes there directly.
- <a id="entry-5-8"></a>**5.8, 5.15:** the limit must allow at least one attempt.
- <a id="entry-5-10"></a>**5.10:** `max_retries` is `max_attempts`.
- <a id="entry-6-1"></a>**6.1:** IDs containing `/` could share a storage path. IDs with special characters get new keys: read old data by `blob_uri`.
- <a id="entry-6-5"></a>**6.5:** a failing model call was repeated forever; it now stops after three attempts.
- <a id="entry-7-27"></a>**7.27:** samples never reached an empty queue that you passed in. They are now background writes: await `_audit_tasks` at shutdown.
- <a id="entry-9-1"></a>**9.1:** plain prose, grayscale and RGBA pages stopped it. It miscounted columns: check your thresholds.
- <a id="entry-9-4"></a>**9.4:** a table passed even if none of its sums was checked. Check stored tables again.
- <a id="entry-9-5"></a>**9.5:** PNGs with a DPI value stopped it, and clean print counted as noise. Train it again.
- <a id="entry-9-7"></a>**9.7:** a text of one very long sentence stayed whole. Embed it again.
- <a id="entry-9-12"></a>**9.12:** it no longer switches traffic or deletes the old index. Switch it yourself, and delete the old index only once you no longer need it to go back.
- <a id="entry-9-15"></a>**9.15:** it missed pairs of fields in another order. Count your documents again.
- <a id="entry-9-18"></a>**9.18:** before training, the method is `uncalibrated`.
- <a id="entry-9-30"></a>**9.30:** `memory_messages` runs oldest first; don't reverse it. Don't send the prompt when `utilization` is above 1.0.
- <a id="entry-9-35"></a>**9.35:** Temporal's default worker refused the workflow.
- <a id="entry-9-36"></a>**9.36:** the example prices have new names. `last_updated` is `None` until you set it.
- <a id="entry-9-40"></a>**9.40:** over the budget, it takes the cheaper option, and `budget_breach` describes that option.
- <a id="entry-9-42"></a>**9.42:** the first eviction raised `NameError`. It needs `structlog`.
- <a id="entry-9-43"></a>**9.43:** input over the limit raised an error. Pins last one call longer: call `evict` once per turn.
- <a id="entry-10-4"></a>**10.4:** the grader sees 12,000 characters, not 1,000. Check your threshold and costs.
- <a id="entry-10-22"></a>**10.22, 13.1:** only comments changed.
- <a id="entry-12-7"></a>**12.7:** observations can't be changed, and unknown keys raise an error.
- <a id="entry-16-2"></a>**16.2:** `kl_divergence` is `None` when it couldn't be measured.
- <a id="entry-16-11"></a>**16.11:** the `WARNING` verdict was missing.
