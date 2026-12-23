# Evaluation identity regression tests (lst-12.10)

Tests evaluation receipt digests, immutable identities, provider evidence, controlled comparisons, and attribution eligibility.

## Use it

- **On its own:** Tests for [lst-12.5](lst-12.5.md), to run with `pytest`. They import that listing as `implementations/evaluation_subject.py`, so save it under this name first. Install `pytest` and `requirements/quickstart.txt`.
- **File:** [chapters/ch12/lst-12.10.txt](../chapters/ch12/lst-12.10.txt) (chapter 12)

## Also good to know

- `test_unknown_backend_makes_identity_gate_inconclusive` never reaches the backend, because its plan is `whole_subject`. Add a controlled pair to test that path.
