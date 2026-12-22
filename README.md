# Architecting Intelligence: Systems Engineering for Production AI Agents and Workflows

Companion code for production AI agents and workflows, covering validation, orchestration, retrieval, and evaluation.

Book updates and early access: https://arizenai.com/architecting-intelligence/?ref=gh-b2-readme#book-signup

[![Companion checks](https://github.com/ai-builders-group/architecting-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/ai-builders-group/architecting-intelligence/actions/workflows/ci.yml)

## Quickstart

Use a Python 3.12 virtual environment. Then run these three commands:

```sh
git clone https://github.com/ai-builders-group/architecting-intelligence.git && cd architecting-intelligence
pip install -r requirements/quickstart.txt
python examples/quickstart.py
```

Output:

```text
Accepted: user_message='Hello' context_limit=2000
Invalid input:
1 validation error for ChatbotInput
user_message
  String should have at least 1 character [type=string_too_short, input_value='', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/string_too_short
```

The quickstart is a companion example, not printed in the book; it uses [Validated chatbot input and output (lst-1.8)](lst/lst-1.8.md).

## Browse by problem

Find the listings the book points to in [LISTINGS.md](LISTINGS.md).

| Chapter | Problem | Selected listings |
| --- | --- | --- |
| Chapter 1 | Control agent actions through typed contracts, approval, and guardrails | [Typed result with reliability checks](lst/lst-1.3.md); [Validated chatbot input and output](lst/lst-1.8.md); [Human approval for tool calls](lst/lst-1.9.md); [Refund validation and escalation](lst/lst-1.11.md); [Bounded tool execution with correction](lst/lst-1.12.md) |
| Chapter 2 | Define agent boundaries and keep requirements aligned with code | [Agent contract interface](lst/lst-2.5.md); [Refund agent contract sketch](lst/lst-2.10.md); [Agent requirements document template](lst/lst-2.18.md); [Agent requirements compliance workflow](lst/lst-2.19.md) |
| Chapter 3 | Allocate reasoning budgets and verify candidate answers | [Reasoning budgets and trace schemas](lst/lst-3.13.md); [Reasoning engine with verifier scoring](lst/lst-3.14.md); [Stubbed reasoning strategy comparison](lst/lst-3.15.md) |
| Chapter 4 | Route requests across model tiers with costs, confidence, and fallbacks | [Model resource and routing schemas](lst/lst-4.1.md); [Confidence-gated tier routing](lst/lst-4.2.md); [Net routing benefit calculator](lst/lst-4.4.md); [Circuit breaker fallback sketch](lst/lst-4.6.md); [Semantic routing with model fallback](lst/lst-4.10.md) |
| Chapter 5 | Manage graph state, critique loops, retries, and checkpoints | [Validation routing with retry limits](lst/lst-5.3.md); [Reflection-enhanced agent state](lst/lst-5.8.md); [ReAct graph with bounded retries](lst/lst-5.10.md); [State reducers for graph updates](lst/lst-5.17.md); [PostgreSQL checkpointer with optimistic locking](lst/lst-5.19.md) |
| Chapter 6 | Keep workflows durable through retries, compensation, and human approval | [Temporal activities for external calls](lst/lst-6.4.md); [Transaction approval workflow](lst/lst-6.5.md); [Typed model activity with retries](lst/lst-6.11.md); [Saga orchestration with reverse compensation](lst/lst-6.14.md); [Human approval for saga compensation](lst/lst-6.18.md) |
| Chapter 7 | Route uncertain actions through approval, checkpoints, and review capacity limits | [Confidence based escalation policy](lst/lst-7.1.md); [Hashed proposals and approval decisions](lst/lst-7.6.md); [Interruptible human approval tool](lst/lst-7.14.md); [PostgreSQL checkpoints with resume tokens](lst/lst-7.20.md); [Adaptive supervision circuit breaker](lst/lst-7.26.md) |
| Chapter 8 | — | No listing for this chapter in this repository |
| Chapter 9 | Extract documents and fit retrieval and conversation memory into context budgets | [Spatial table extraction schemas](lst/lst-9.2.md); [Adaptive semantic text splitting](lst/lst-9.7.md); [Confidence gated metadata filter extraction](lst/lst-9.17.md); [Event driven document embedding processor](lst/lst-9.22.md); [Cost based context strategy selection](lst/lst-9.40.md); [Conversation summaries with fact verification](lst/lst-9.45.md) |
| Chapter 10 | Retrieve relevant context with vector, text, and graph queries | [Parent and child retrieval schemas](lst/lst-10.1.md); [Retrieval relevance grader stub](lst/lst-10.4.md); [Hybrid retrieval configuration and result schemas](lst/lst-10.14.md); [Hybrid retrieval with reciprocal rank fusion](lst/lst-10.15.md); [Typed graph triple writes](lst/lst-10.21.md); [Leiden graph community detection](lst/lst-10.22.md) |
| Chapter 11 | Detect rule drift and retrieve recent or archived event signals | [Ontology drift and guarded rule updates](lst/lst-11.9.md); [Event signals and summary batches](lst/lst-11.12.md); [In-memory event vector buffer](lst/lst-11.13.md); [Event batch summarization](lst/lst-11.14.md); [Recent and historical event retrieval](lst/lst-11.15.md) |
| Chapter 12 | Bind evaluation evidence to comparable subjects and release decisions | [Evaluation identity and comparison receipts](lst/lst-12.5.md); [Evidence-bound evaluator results](lst/lst-12.6.md); [Typed metric evaluation protocol](lst/lst-12.7.md); [Evidence-bound release authorization](lst/lst-12.9.md); [Evaluation identity regression tests](lst/lst-12.10.md) |
| Chapter 13 | Authorize effects and check synthetic attacks for unauthorized changes | [Effect authorization with single-use capabilities](lst/lst-13.1.md); [Synthetic effect discovery contracts](lst/lst-13.3.md); [Canary leakage and task utility gate](lst/lst-13.4.md) |
| Chapter 14 | — | No listing for this chapter in this repository |
| Chapter 15 | Choose retrieval or fine-tuning under privacy, update, and cost constraints | [Knowledge substrate cost router](lst/lst-15.1.md); [Fine-tuning breakeven cost model](lst/lst-15.4.md); [Fine-tuning architecture decision record](lst/lst-15.5.md); [Retrieval versus fine-tuning decision tree](lst/lst-15.6.md); [SQL dialect fine-tuning decision example](lst/lst-15.7.md) |
| Chapter 16 | Prepare, validate, activate, and monitor model adapters | [Shared-support KL divergence monitor](lst/lst-16.2.md); [Synthetic training data rejection sampling](lst/lst-16.3.md); [Adapter composition compiler pseudocode](lst/lst-16.7.md); [Adapter admission and activation receipts](lst/lst-16.8.md); [Model adapter release pipeline](lst/lst-16.9.md); [Model card from pipeline artifacts](lst/lst-16.11.md) |
| Chapter 17 | Validate metric requests and preserve source-specific meanings | [Typed MCP metrics tool](lst/lst-17.9.md) |
| Chapter 18 | Declare an agent interface, authentication, and metrics summary capability | [Metrics agent capability card](lst/lst-18.2.md) |
| Chapter 19 | — | No listing for this chapter in this repository |
| Chapter 20 | — | No listing for this chapter in this repository |

## Running a listing

Where a listing page gives run instructions, follow them. Some listings need packages, services or earlier listings that their pages don't name. Most files define code to import rather than printing output. If the page names a requirements file, install it. `pip install -r requirements.txt` installs the common packages most listings use, so it is the usual full install. Listings marked as needing an earlier listing build on that one's definitions.

Known issues:

- **9.3 and 9.4** can accept a table that contains a wrong figure (for example, in a row that doesn't add up when no column heading contains "Total", or a total that is off by less than 1%), or that lacks a cell only one model read. They read only the first table on a page. They don't accept a correct table that has a subtotal row or no totals row: 9.3 marks it `escalated`, and 9.4 raises `HumanEscalationRequired`.
- **10.15**, with fallback on: the results are marked `is_partial` if one of the two searches fails. The list is empty, without any mark, if both fail or if one fails and the other finds nothing.
- **4.5** estimates the calibration error from the midpoint of each bin, as the book explains, so its alarm can differ from the exact formula.
- **9.45** compares values only, so two swapped amounts can pass. It knows IDs, dates and amounts only in some formats: `$500` or `12%`, but not "500 euros" or a bare order number.
- **5.9** doesn't count the tokens of a call that gives no usable verdict (a refusal, an empty reply or a cut-off one). **5.13** misses them for a refusal or a cut-off reply.
- **4.10, 5.9, 5.12, 5.13, 6.11, 9.8, 9.17 and 9.45** call `gpt-6-luna`. It rejects `max_tokens`, and it rejects `temperature=0` unless `reasoning_effort` is `"none"`, so all eight send that effort, and 6.11, 9.8, 9.17 and 9.45 send `max_completion_tokens`. An older model or another provider may need other settings. 6.11 accepts only the model names in its `Literal` list. **9.35** leaves the model name to you and still sends `max_tokens`: change that to `max_completion_tokens` if you choose a current OpenAI model.
- **5.19** needs a PostgreSQL driver that `requirements/postgres.txt` doesn't install: `psycopg[binary]` with SQLAlchemy 2.1 or newer, `psycopg2-binary` with 2.0.
- **7.16** needs `langgraph-checkpoint-postgres` and `psycopg[binary]`, which no requirements file installs. Before the first run, create the saver's tables once with `await AsyncPostgresSaver(pool).setup()`, on connections with `autocommit=True` and `row_factory=dict_row`. Its `AgentState` needs a `mandatory_review` field that your own risk rules set.
- **7.24** has no verifier model yet: `_verify_single` raises until you call one there, and until then no proposal runs on its own.
- **9.41, 10.3, 10.5 and 10.15** need an `acl_groups text[]` column in `child_chunks`, and all but 10.15 also in `parent_documents`. Until you fill it, every search comes back empty. If everyone in a tenant may read everything, give every row one shared group and pass that.
- **10.3 and 10.15** need your own `_embed`, with the model that built your index. Until you write it, 10.3 raises `NotImplementedError`. So does 10.15 with fallback off; with fallback on, you get text matches only, marked `is_partial`.
- **9.41** compares the version you pass with the one it cached. Compute that version with 9.38 after every change; until you do, old text can still be served. Compute the new version only once the search can see the change. Otherwise the old text is stored under the new version and stays until it expires, even with `STRONG`. Pass each document's `acl_groups` to 9.38 as well: without them, a change of groups goes unnoticed until you empty the cache. After a deletion or a change of groups, call `purge_shard` in every process. Don't call `invalidate_shard` for it: with `EVENTUAL`, the old text can go out again until the refresh succeeds. The search covers only the shard you pass. Give every chunk's metadata the `domain` that 9.38 sees on its document, or `default`: chunks without it are never found.
- **16.9** doesn't store the rollout state yet: `_upsert_deployment_with_version_check` raises until you run its query with your own database client, and until then no traffic moves.
- **9.9** refuses a document that is longer than the model can read. Split it first.
- **10.4** is a stub: until you call your own grader model in `grade_retrieval`, it calls every document relevant, with a confidence of 0.92. Until then 10.5 filters nothing.
- **9.16 and 9.17** filter by `document_date`, the day a document was written. A question about the rule that applied in a period misses an older rule that was still in force.
- **16.2** labels a failed measurement `NOMINAL`. Before you rely on the label, check that `kl_divergence` has a value.
- **16.9** looks at the errors only after the minimum time and the minimum number of requests of a phase. With the policy in 16.10, a failing model keeps half of the traffic for at least 24 hours and until it has had 50,000 requests. At full traffic, it keeps all of it until 100,000 requests. Set an alert on the error rate. When it fires, stop the rollout job first, then roll back by hand.
- **9.39** counts the queries of its own process only. With 50 processes, each one sees about a fiftieth of the traffic, so the cache reuse and the daily cost in **9.40** come out far too low, and the budget check can pass although you overspend. With several processes, count in a shared store such as Redis.
- **10.21** takes `evidence_hash` from the caller. Compute it in your own code from the chunk's text, and never ask the model for it: a model invents a value, and another one on a retry, so every edge is written twice. The same goes for `source_hash` in Listing 10-19 of the book.
- **12.9** lets an agent carry on when its quality slips. A regression blocks only the next step up (`HOLD` or `ESCALATE`), and the current grant stays until its lease ends. If your agent acts without a person's approval, keep the lease short and take the grant back yourself while you look for the cause.

Don't use 9.3 and 9.4 on real invoices or other financial documents without your own checks.

## What is checked

CI checks that every pointer resolves and that every Python file in `chapters/` compiles on Python 3.12, and it runs the standalone listings. It doesn't test the code against live services. Details: [MAINTAINING.md](docs/MAINTAINING.md).

## Errata

Fixes to the listings, and what to do if you copied one: [CHANGELOG.md](CHANGELOG.md).

Report a difference from the book or a failing listing with the [errata form](https://github.com/ai-builders-group/architecting-intelligence/issues/new?template=errata.yml).

## Licenses

Code is released under the MIT license (`LICENSE`). Diagrams and other non-code content are released under CC BY 4.0 (`LICENSE-CONTENT`). Copyright 2026 AI Builders Group.
