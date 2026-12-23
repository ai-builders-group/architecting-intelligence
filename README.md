# Architecting Intelligence: Systems Engineering for Production AI Agents and Workflows

This repository holds the full code for the 148 listings that carry a repository link in the book.

[![Companion checks](https://github.com/ai-builders-group/architecting-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/ai-builders-group/architecting-intelligence/actions/workflows/ci.yml)

- **You have a listing number from the book?** Search for it in [LISTINGS.md](LISTINGS.md) in this form: `lst-6.18`. The number opens its page, the path opens the code. A number that isn't there has no file: that listing is printed in the book only.
- **You copied a listing before?** [CHANGELOG.md](CHANGELOG.md) says what was wrong and what to do now. Sometimes a new copy isn't enough.
- **You're new here?** Try the example below.

## Get the repository

You need Python 3.12 or newer. The first example needs no key and no service.

```sh
git clone https://github.com/ai-builders-group/architecting-intelligence.git
cd architecting-intelligence
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements/quickstart.txt
```

On Windows, use `py -m venv .venv` and `.venv\Scripts\activate` for the third and fourth line.

## Try it: a valid refund that must not go out

An agent proposes the same $40 refund twice, both times with 92% confidence. Once it may go out. Once the order has only $25 left to refund, and a person has to decide.

```sh
python examples/refund_decision.py
```

```text
$40 refund, confidence 92%, $100 left to refund
  goes out
$40 refund, confidence 92%, $25 left to refund
  stopped, a person decides: refundable_remaining {'amount': 40.0, 'limit': 25.0}
```

The decision code is [lst-1.11](lst/lst-1.11.md). The confidence is a fixed number here, the policy is a stub, and no money moves. The example itself isn't printed in the book. A smaller one, `examples/quickstart.py`, checks an input with [lst-1.8](lst/lst-1.8.md).

## Browse by problem

| Chapter | Problem | Selected listings |
| --- | --- | --- |
| Chapter 1 | Control agent actions through typed contracts, approval, and guardrails | [1.3 Typed result with reliability checks](lst/lst-1.3.md); [1.8 Validated chatbot input and output](lst/lst-1.8.md); [1.9 Human approval for tool calls](lst/lst-1.9.md); [1.11 Refund validation and escalation](lst/lst-1.11.md); [1.12 Bounded tool execution with correction](lst/lst-1.12.md) |
| Chapter 2 | Define agent boundaries and keep requirements aligned with code | [2.5 Agent contract interface](lst/lst-2.5.md); [2.10 Refund agent contract sketch](lst/lst-2.10.md); [2.18 Agent requirements document template](lst/lst-2.18.md); [2.19 Agent requirements compliance workflow](lst/lst-2.19.md) |
| Chapter 3 | Allocate reasoning budgets and verify candidate answers | [3.13 Reasoning budgets and trace schemas](lst/lst-3.13.md); [3.14 Reasoning engine with verifier scoring](lst/lst-3.14.md); [3.15 Stubbed reasoning strategy comparison](lst/lst-3.15.md) |
| Chapter 4 | Route requests across model tiers with costs, confidence, and fallbacks | [4.1 Model resource and routing schemas](lst/lst-4.1.md); [4.2 Confidence-gated tier routing](lst/lst-4.2.md); [4.4 Net routing benefit calculator](lst/lst-4.4.md); [4.6 Circuit breaker fallback sketch](lst/lst-4.6.md); [4.10 Semantic routing with model fallback](lst/lst-4.10.md) |
| Chapter 5 | Manage graph state, critique loops, retries, and checkpoints | [5.3 Validation routing with retry limits](lst/lst-5.3.md); [5.8 Reflection-enhanced agent state](lst/lst-5.8.md); [5.10 ReAct graph with bounded retries](lst/lst-5.10.md); [5.17 State reducers for graph updates](lst/lst-5.17.md); [5.19 PostgreSQL checkpointer with optimistic locking](lst/lst-5.19.md) |
| Chapter 6 | Keep workflows durable through retries, compensation, and human approval | [6.4 Temporal activities for external calls](lst/lst-6.4.md); [6.5 Transaction approval workflow](lst/lst-6.5.md); [6.11 Typed model activity with retries](lst/lst-6.11.md); [6.14 Saga orchestration with reverse compensation](lst/lst-6.14.md); [6.18 Human approval for saga compensation](lst/lst-6.18.md) |
| Chapter 7 | Route uncertain actions through approval, checkpoints, and review capacity limits | [7.1 Confidence based escalation policy](lst/lst-7.1.md); [7.6 Hashed proposals and approval decisions](lst/lst-7.6.md); [7.14 Interruptible human approval tool](lst/lst-7.14.md); [7.20 PostgreSQL checkpoints with resume tokens](lst/lst-7.20.md); [7.26 Adaptive supervision circuit breaker](lst/lst-7.26.md) |
| Chapter 8 | — | Printed in the book only |
| Chapter 9 | Extract documents and fit retrieval and conversation memory into context budgets | [9.2 Spatial table extraction schemas](lst/lst-9.2.md); [9.7 Adaptive semantic text splitting](lst/lst-9.7.md); [9.17 Confidence gated metadata filter extraction](lst/lst-9.17.md); [9.22 Event driven document embedding processor](lst/lst-9.22.md); [9.40 Cost based context strategy selection](lst/lst-9.40.md); [9.45 Conversation summaries with fact verification](lst/lst-9.45.md) |
| Chapter 10 | Retrieve relevant context with vector, text, and graph queries | [10.1 Parent and child retrieval schemas](lst/lst-10.1.md); [10.4 Retrieval relevance grader](lst/lst-10.4.md); [10.14 Hybrid retrieval configuration and result schemas](lst/lst-10.14.md); [10.15 Hybrid retrieval with reciprocal rank fusion](lst/lst-10.15.md); [10.21 Typed graph triple writes](lst/lst-10.21.md); [10.22 Leiden graph community detection](lst/lst-10.22.md) |
| Chapter 11 | Detect rule drift and retrieve recent or archived event signals | [11.9 Ontology drift and guarded rule updates](lst/lst-11.9.md); [11.12 Event signals and summary batches](lst/lst-11.12.md); [11.13 In-memory event vector buffer](lst/lst-11.13.md); [11.14 Event batch summarization](lst/lst-11.14.md); [11.15 Recent and historical event retrieval](lst/lst-11.15.md) |
| Chapter 12 | Bind evaluation evidence to comparable subjects and release decisions | [12.5 Evaluation identity and comparison receipts](lst/lst-12.5.md); [12.6 Evidence-bound evaluator results](lst/lst-12.6.md); [12.7 Typed metric evaluation protocol](lst/lst-12.7.md); [12.9 Evidence-bound release authorization](lst/lst-12.9.md); [12.10 Evaluation identity regression tests](lst/lst-12.10.md) |
| Chapter 13 | Authorize effects and check synthetic attacks for unauthorized changes | [13.1 Effect authorization with single-use capabilities](lst/lst-13.1.md); [13.3 Synthetic effect discovery contracts](lst/lst-13.3.md); [13.4 Canary leakage and task utility gate](lst/lst-13.4.md) |
| Chapter 14 | — | Printed in the book only |
| Chapter 15 | Choose retrieval or fine-tuning under privacy, update, and cost constraints | [15.1 Knowledge substrate cost router](lst/lst-15.1.md); [15.4 Fine-tuning breakeven cost model](lst/lst-15.4.md); [15.5 Fine-tuning architecture decision record](lst/lst-15.5.md); [15.6 Retrieval versus fine-tuning decision tree](lst/lst-15.6.md); [15.7 SQL dialect fine-tuning decision example](lst/lst-15.7.md) |
| Chapter 16 | Prepare, validate, activate, and monitor model adapters | [16.2 Shared-support KL divergence monitor](lst/lst-16.2.md); [16.3 Synthetic training data rejection sampling](lst/lst-16.3.md); [16.7 Adapter composition compiler pseudocode](lst/lst-16.7.md); [16.8 Adapter admission and activation receipts](lst/lst-16.8.md); [16.9 Model adapter release pipeline](lst/lst-16.9.md); [16.11 Model card from pipeline artifacts](lst/lst-16.11.md) |
| Chapter 17 | Validate metric requests and preserve source-specific meanings | [17.9 Typed MCP metrics tool](lst/lst-17.9.md) |
| Chapter 18 | Declare an agent interface, authentication, and metrics summary capability | [18.2 Metrics agent capability card](lst/lst-18.2.md) |
| Chapter 19 | — | Printed in the book only |
| Chapter 20 | — | Printed in the book only |

## Before you use a listing

- **Read its page first.** It says whether the file runs on its own, which earlier listings it builds on, what to install and what you have to add yourself.
- **Known problems stand at the top of the page they concern.** All of them together: [KNOWN_ISSUES.md](docs/KNOWN_ISSUES.md).
- **Most files define code to import** and print nothing. `python tools/get_listing.py lst-5.12` writes such a listing, with everything it builds on, into one file you can import.
- **Don't use 9.3 and 9.4 on real invoices** or other financial documents without your own checks.

`pip install -r requirements.txt` installs the packages most listings use. Databases and other services: [SERVICES.md](docs/SERVICES.md).

## What is checked

- **On every change, by GitHub:** each of the 148 links in the book leads to a file, every `.py` listing compiles, and the 68 listings that run on their own are run once. The badge above shows the last result.
- **Before a release:** every excerpt printed in the book is compared with its file here.
- **Not checked by GitHub:** the repository's own tests, and the code against real databases, services or models. What was tested beyond that, and how, stands with each release in the [changelog](CHANGELOG.md).

Try a listing with your own data and models before you deploy it. Details: [MAINTAINING.md](docs/MAINTAINING.md).

## Found a mistake?

Use the [errata form](https://github.com/ai-builders-group/architecting-intelligence/issues/new?template=errata.yml) for a difference from the book or a listing that fails.

## The book

[Book page and early access](https://arizenai.com/architecting-intelligence/?ref=gh-b2-readme#book-signup)

## Licenses

Code is released under the MIT license (`LICENSE`). Diagrams and other non-code content are released under CC BY 4.0 (`LICENSE-CONTENT`). Copyright 2026 AI Builders Group.
