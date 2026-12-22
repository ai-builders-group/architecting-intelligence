# chapters/ch02/lst-2.12.py
from typing import Literal

from pydantic import BaseModel, Field

# --8<-- [start:lst-2.12]
# lst-2.12 (continues lst-2.11)
from decimal import Decimal
from pydantic import ConfigDict, model_validator
REFUND_AUTO_LIMIT = Decimal("100")  # (1)

class NeedsManager(Exception):
    pass

class RefundDecision(BaseModel):
    """Binding output contract; Email and Database depend on this structure."""
    model_config = ConfigDict(extra="forbid")  # an undeclared field fails
    outcome: Literal["approve", "deny", "escalate"]  # (2)
    order_id: str
    refund_amount: Decimal = Field(..., ge=0, decimal_places=2, strict=True)
    reasoning: str = Field(..., min_length=100)
    policy_section: str = Field(
        ..., description="The refund policy clause applied")
    confidence: float = Field(..., ge=0.0, le=1.0, strict=True)

    @model_validator(mode="after")
    def cap_autonomous_refund(self):  # (3)
        if self.outcome == "approve" and self.refund_amount > REFUND_AUTO_LIMIT:
            raise NeedsManager("above REFUND_AUTO_LIMIT")
        return self
# --8<-- [end:lst-2.12]


if __name__ == "__main__":
    fields = dict(reasoning="x" * 100, policy_section="A", confidence=0.9)
    ok = RefundDecision(outcome="approve", order_id="o-1",
                        refund_amount=Decimal("80.00"), **fields)
    assert ok.refund_amount == Decimal("80.00")
    try:
        RefundDecision(outcome="approve", order_id="o-2",
                       refund_amount=Decimal("101.00"), **fields)
    except NeedsManager:
        print("lst-2.12: over-limit approval raises NeedsManager")
    else:
        raise SystemExit("lst-2.12: the cap did not fire")
