"""The same refund, once allowed and once stopped. Uses the decision code of lst-1.11.

A companion example, not printed in the book. No key, no network, and no money moves.
The confidence is a fixed number in lst-1.11, and its policy is a stub.
"""

import runpy
from pathlib import Path

LISTING = Path(__file__).resolve().parents[1] / "chapters/ch01/lst-1.11.py"
agent = runpy.run_path(str(LISTING))["L3Agent"](whitelist=["issue_refund"])


def decide(remaining: float) -> None:
    """Propose the same $40 refund for an order that can still refund `remaining`."""
    result = agent.process_refund(
        order_id="ABCD1234",
        amount=40.0,
        reason="Duplicate charge",
        refundable_remaining=remaining,
    )
    print(f"$40 refund, confidence {result.confidence_score:.0%}, ${remaining:.0f} left to refund")
    if result.safe:
        print("  goes out")
    for violation in result.violations:
        print(f"  stopped, a person decides: {violation.rule} {violation.violated_by}")


decide(remaining=100.0)
decide(remaining=25.0)
