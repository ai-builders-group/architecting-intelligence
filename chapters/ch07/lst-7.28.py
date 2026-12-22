# --8<-- [start:lst-7.28]
# src/agent/proposal.py
from typing import Any, Protocol
from pydantic import BaseModel, Field

class Step(BaseModel):
    """A single step in an agentic plan."""
    action: str
    tool: str
    args: dict[str, Any]
    confidence: ConfidenceSignals

class Proposal(BaseModel):
    """The whole staged plan, shown once, with the escalated steps highlighted."""
    steps: list[Step]
    highlight: list[Step]
    risk_score: float = Field(ge=0.0, le=1.0)
    rationale: str
    # Covers tenant, run, ordered actions, arguments and preconditions,
    # automatic steps included.
    content_hash: str

async def execute_with_coalescing(
    plan: list[Step],
    escalation_policy: EscalationPolicy,
) -> None:
    """
    Stage every step without side effects and show the reviewer the whole plan
    once, with the escalated steps highlighted. At commit, the approved hash must
    match the exact snapshot being applied and each precondition must still hold
    on live state; any change needs a new review. A timeout or rejection commits
    nothing. With no escalation, policy alone governs the plan.
    """
    proposal_buffer: list[Step] = []
    staged: list[Step] = []
    
    for step in plan:
        staged.append(plan_step(step))  # stages only, no side effects
        
        escalate, reason = should_escalate(
            step.confidence,
            escalation_policy
        )
        
        if escalate:
            proposal_buffer.append(staged[-1])
    
    # If any step was uncertain, pause and show the whole plan once
    approved_hash = None
    if proposal_buffer:
        proposal = build_proposal(staged, highlight=proposal_buffer)
        decision = await ask_human(proposal, timeout_seconds=3600)
        
        if decision is None or not decision.approved:
            return  # nothing was applied
        if decision.proposal_hash != proposal.content_hash:
            raise PermissionError("wrong plan")
        approved_hash = decision.proposal_hash

    # commit_steps re-checks the hash against the snapshot and each precondition
    # against live state before applying anything
    await commit_steps(staged, required_hash=approved_hash)
# --8<-- [end:lst-7.28]
