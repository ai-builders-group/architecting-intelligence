# Known problems

Each of these also stands at the top of the page of the listing it concerns. Smaller points stand only there, at the bottom. Mistakes that are already corrected, and what to do if you copied one: [CHANGELOG.md](../CHANGELOG.md).

## Chapter 1

- **1.9** doesn't record that an approval was used: a second call of `execute_if_approved` runs the tool again. Store which approvals were executed, and refuse those.
- **1.12** repeats a call that timed out, although it may already have taken effect. Give each call an idempotency key, or retry only tools that are safe to run twice.

## Chapter 2

- **2.13** lets every `SELECT` pass, for every table and every customer: `sql_guardrail` only checks that the SQL reads. Run the SQL that passes with a database role that sees only the rows of the signed-in customer.
- **2.12** approves up to 100 without a person. The limit has no currency, and it applies to each decision: two refunds for one order aren't added up. Set `REFUND_AUTO_LIMIT` to your own amount, and check the currency and the total yourself.
- **2.5** only declares its limits. Nothing here enforces `context_scope`, `tools` or `guardrails`, whatever the docstrings say: your own dispatcher has to.

## Chapter 4

- **4.5** estimates the calibration error from the midpoint of each bin, as the book explains, so its alarm can differ from the exact formula.
- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.

## Chapter 5

- **5.19** has no tenant filter: `list_pending_human_reviews` returns the rows of every tenant, and `load` takes any `execution_id`. Add a tenant column, fill it in `save`, and filter both by the signed-in tenant.
- **5.8** only stores `available_tools` and `tool_results`. Before each call, your agent has to check the list and look for an earlier result itself. Otherwise any tool can run, and a repeated call runs twice.
- **5.16**: don't use the history to decide whether a step has already run. `prune_history` deletes old entries, and then the step looks as if it never ran. Keep idempotency keys of your own.
- **5.9** doesn't count the tokens of a call that gives no usable verdict (a refusal, an empty reply or a cut-off one). **5.13** misses them for a refusal or a cut-off reply.
- **5.19** needs a PostgreSQL driver that `requirements/postgres.txt` doesn't install: `psycopg[binary]` with SQLAlchemy 2.1 or newer, `psycopg2-binary` with 2.0.

## Chapter 6

- **6.5** never reads `amount`: every transaction with a risk score of 0.7 or less is approved without a person, whatever the sum. Add your own limit before anything is approved by itself.
- **6.5** doesn't know who decides: whoever can send the signal `approve` approves. Check the person before you send it, and record who decided.
- **6.14 and 6.18** run a forward activity up to three times, also after a timeout that came after the booking. Make each one idempotent by its business key, or a customer can be booked or charged twice.
- **6.15** returns normally for `non_refundable` and `travel_credit`, so **6.14** reports `compensated` although the money isn't back. 6.14 doesn't look at what an undo returns. Let yours raise a non-retryable error for these two: then 6.14 reports `compensation_failed` and calls `escalate_to_human`.

## Chapter 7

- **7.25** decides only by the vote of the verifiers: it never reads `policy` or the confidence score. An action far below your threshold runs by itself if they agree. Ask `should_escalate` of 7.1 first, from a file of its own because both define `ConfidenceSignals`, and send what it flags to a person instead of to 7.25.
- **7.26** lets every unflagged action run by itself, in co-pilot mode too: `gate` ignores that mode, so it changes nothing in **7.25**. When `get_mode()` says `copilot`, send everything to a person yourself.
- **7.23 and 7.25** don't store the action: the checkpoint holds only the state. After the approval, nothing knows what to run, and no error says so. Store the action with the run.
- **7.21** makes a new checkpoint and a new link on every call of `ask_human`. If your run is retried, the same action can be approved twice and then runs twice. Note with the run that you have asked, and don't ask again when it's repeated.
- **7.13** expects a `content_hash`, and nothing here computes it. Decisions are stored under it, so a constant or partial hash lets an old approval release a changed action. Compute it for each proposal, over the tenant, the action, its arguments and the cost. 7.6 shows how it does that for its own proposal.
- **7.6** leaves `financial_impact`, `approver_ids` and `requested_by` out of `content_hash`: if one of them changes, the old approval stays valid. Add whatever your approval depends on.
- **7.8** doesn't show the steps, but **7.9** runs them: the reviewer approves tool calls that they never saw. Show the tool and the arguments of each step too.
- **7.17 and 7.18** show an unknown cost as $0.00, so the approver thinks that the action is free. Print `unknown` if `estimated_cost` is `None`.
- **7.19** answers every click with `ok`, but only the first decision counts. Somebody who rejects too late believes that the action was stopped. Read the stored decision back, and show the person which one applies.
- **7.2** also answers `False` when the queue is full, and that looks like "no review needed". Run an action on a `False` only if its confidence reaches your threshold and your own risk rules don't require a review. Otherwise refuse it.
- **7.16** needs `langgraph-checkpoint-postgres` and `psycopg[binary]`, which no requirements file installs. Before the first run, create the saver's tables once with `await AsyncPostgresSaver(pool).setup()`, on connections with `autocommit=True` and `row_factory=dict_row`. Its `AgentState` needs a `mandatory_review` field that your own risk rules set.
- **7.24** has no verifier model yet: `_verify_single` raises until you call one there, and until then no proposal runs on its own.

## Chapter 9

- **9.3 and 9.4** can accept a table that contains a wrong figure (for example, in a row that doesn't add up when no column heading contains "Total", or a total that is off by less than 1%), or that lacks a cell only one model read. They read only the first table on a page. They don't accept a correct table that has a subtotal row or no totals row: 9.3 marks it `escalated`, and 9.4 raises `HumanEscalationRequired`.
- Don't use 9.3 and 9.4 on real invoices or other financial documents without your own checks.
- **9.41** compares the version you pass with the one it cached. Compute that version with 9.38 after every change; until you do, old text can still be served. Compute the new version only once the search can see the change. Otherwise the old text is stored under the new version and stays until it expires, even with `STRONG`. Pass each document's `acl_groups` to 9.38 as well: without them, a change of groups goes unnoticed until you empty the cache. After a deletion or a change of groups, call `purge_shard` in every process. Don't call `invalidate_shard` for it: with `EVENTUAL`, the old text can go out again until the refresh succeeds. The search covers only the shard you pass. Give every chunk's metadata the `domain` that 9.38 sees on its document, or `default`: chunks without it are never found.
- **9.41, 10.3, 10.5 and 10.15** need an `acl_groups text[]` column in `child_chunks`, and all but 10.15 also in `parent_documents`. Until you fill it, every search comes back empty. **10.15** also looks for the tenant under `tenant_id` in the `metadata` of each chunk, not in the column that 10.3 uses: without it, its list is empty too. If everyone in a tenant may read everything, give every row one shared group and pass that.
- **9.2** accepts a total that is off by up to 1%: 10,000 on 1,000,000. Lower `tolerance` in both sum checks before you use it for money.
- **9.3** drops a cell from the `escalated` table if the tiebreaker missed it, even if the first two readings agree. Let the reviewer compare it with the page itself.
- **9.4** checks only the sums after `reflection_fn`, which can change figures or drop rows until they fit. Compare its table with the first reading before you accept it.
- **9.13** misses text that was added at the end of a document, unless the strategy is `contextual_prepend` or `late_chunking`: no old chunk holds that line, so nothing is indexed again and the addition is never found. Handle added lines yourself.
- **9.20** checks only the tenant. Anyone in it can change every field of a chunk with `submit_correction`, access groups included, and read the stored values with `diagnose_null_result`. Check the permission before both.
- **9.22** doesn't look at the order of events: an older one that arrives late replaces the newer text, or brings a deleted document back. Keep the events of one document in order, and drop any that is older than the last one you applied. Remember that time for deleted documents too.
- **9.22** keeps the chunks that are already indexed when you destroy a document's key: a search still finds them. Send a `DOCUMENT_DELETED` event or call `delete_key` too.
- **9.23** calls `read_from_offset` once. If your reader returns only one batch, the replay ends there and reports success, and the rest is missing from the index. Let the reader go on to the end of the log.
- **9.35** loads messages by ID only: a wrong job can put another tenant's messages into a summary. Let `get_messages_by_ids` filter by `tenant_id` and `session_id` too.
- **9.35** stores whatever comes back: an empty reply deletes the old summary, and a cut-off one replaces it. Keep the old one unless `finish_reason` is `stop` and the reply has text.
- **9.45** compares values only, so two swapped amounts can pass. It knows IDs, dates and amounts only in some formats: `$500` or `12%`, but not "500 euros" or a bare order number.
- **9.39**: nothing here calls `record_query`. Call it for every query, or the rate stays 0 and the budget check in **9.40** always passes. 9.39 counts the queries of its own process only. With 50 processes, each one sees about a fiftieth of the traffic, so the cache reuse and the daily cost in **9.40** come out wrong. Usually they're far too low, and the budget check can pass although you overspend. With several processes, count in a shared store such as Redis.
- **9.9** refuses a document that is longer than the model can read. Split it first.

## Chapter 10

- **10.21** takes `evidence_hash` from the caller. Compute it in your own code from the chunk's text, and never ask the model for it: a model invents a value, and another one on a retry, so every edge is written twice. The same goes for `source_hash` in Listing 10-19 of the book.
- **10.15**, with fallback on: the results are marked `is_partial` if one of the two searches fails. The list is empty, without any mark, if both fail or if one fails and the other finds nothing.
- **10.3 and 10.15** need your own `_embed`, with the model that built your index. Until you write it, 10.3 raises `NotImplementedError`. So does 10.15 with fallback off; with fallback on, you get text matches only, marked `is_partial`.
- **10.4** has no grader model yet: `_ask_grader` raises until you call one there.

## Chapter 11

- **11.9** puts approved rules live only in the memory of its own process. After a restart, or in another process, the old rules are back. Store the rules and their version yourself after `release`, and load them at the start.
- **11.12** leaves `metadata` and `event_id` out of `content_hash`. If two events of the same moment differ only there, **11.13** drops the second, for example the same error in two tenants. Put what tells them apart into `source` or `content`.

## Chapter 12

- **12.9** keeps the current grant after a quality regression unless you set `uncertain_quality_disposition` to `ABSTAIN_DEGRADE`. With that setting, an inconclusive result degrades the agent too. The degraded grant expires at once, so give it a later expiry if the agent should still read. The gate sends no page, and the agent keeps its grant until the decision is signed or the lease ends, so alert the signer yourself.
- **12.9** trusts the radius that you pass to `assert_effect_authorized`: the digests of the attestation and of the traffic admission are recorded, never checked. Check both yourself, and build the radius from what really runs, or traffic can go beyond the limit.

## Chapter 13

- **13.1** checks only the number of uses and the expiry in `consume_capability`. If a permission is withdrawn after the decision, the payment or message still goes out. Right before the effect, check that nothing was withdrawn and that `request_record_digest` belongs to the request you run.
- **13.4** misses a leaked canary that holds a quote, a backslash or a line break, because it searches the escaped JSON. Use canaries of letters and digits only.

## Chapter 16

- **16.8** doesn't check again in `schedule`: an adapter that was withdrawn or has expired since it was published still serves. When that happens, fence its generation, and let your runtime's `publication_record` return `None` for it: then `schedule` refuses it.
- **16.9** rolls out without reading the evaluation: a model that failed it, or was trained on contaminated data, still goes to all users. Before `deploy_model`, check that `overall_verdict` is `PASSED`, that harness and job belong together, and that `is_decontaminated` is true. Refuse a harness with a test whose `passed` is `None` too: the verdict ignores it.
- **16.9** looks at the errors only after the minimum time and the minimum number of requests of a phase. With the policy in 16.10, a failing model keeps half of the traffic for at least 24 hours and until it has had 50,000 requests. At full traffic, it keeps all of it until 100,000 requests. Set an alert on the error rate. When it fires, stop the rollout job first, then roll back by hand. Latency and quality aren't looked at earlier either, and a metrics endpoint that doesn't answer is noticed only after the minimum time. By hand means: set `green_pct` to 0 where your router reads it, raise the stored `version` by one, and check that no request reaches the new model. Don't simply start the job again: it begins at SHADOW and rolls out once more.
- **16.9** doesn't store the rollout state yet: `_upsert_deployment_with_version_check` raises until you run its query with your own database client, and until then no traffic moves.
