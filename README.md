# Architecting Intelligence: Systems Engineering for Production AI Agents and Workflows

This repository holds the files for the 148 listings that carry a repository link in the book. Some are sketches, and their pages say so.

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

[All 20 chapters by engineering problem](BROWSE.md), from approval and workflow recovery to retrieval, evaluation and model rollout. Chapters 8, 14, 19 and 20 are printed in the book only.

## Before you use a listing

- **Read its page first.** It says whether the file runs on its own, which earlier listings it builds on, what to install and what you have to add yourself, also where the code gives no error without it.
- **Known problems stand at the top of the page they concern**, smaller points at its bottom. All known problems together: [KNOWN_ISSUES.md](docs/KNOWN_ISSUES.md).
- **Most files define code to import** and print nothing. `python tools/get_listing.py lst-5.12` writes such a listing, with everything it builds on, into one file you can import.
- **Don't use 9.3 and 9.4 on real invoices** or other financial documents without your own checks.

`pip install -r requirements.txt` installs the packages most listings use. Databases and other services: [SERVICES.md](docs/SERVICES.md).

## What is checked

- **On every change, by GitHub:** each of the 148 links in the book leads to a file, every `.py` listing compiles, and the 68 listings that run on their own are run once. The badge above shows the last result. A listing that is known to fail would stand in [`tools/known_issues.tsv`](tools/known_issues.tsv) and not turn the badge red; that list is empty.
- **Before a release:** every excerpt printed in the book is compared with its file here.
- **Not checked by GitHub:** the repository's own tests, and the code against real databases, services or models. What was tested beyond that, and how, stands with each release in the [changelog](CHANGELOG.md).

Try a listing with your own data and models before you deploy it. Details: [MAINTAINING.md](docs/MAINTAINING.md).

## Found a mistake?

Use the [errata form](https://github.com/ai-builders-group/architecting-intelligence/issues/new?template=errata.yml) for a difference from the book or a listing that fails.

## The book

[Book page and early access](https://arizenai.com/architecting-intelligence/?ref=gh-b2-readme#book-signup)

## Licenses

Code is released under the MIT license (`LICENSE`). Diagrams and other non-code content are released under CC BY 4.0 (`LICENSE-CONTENT`). Copyright 2026 AI Builders Group.
