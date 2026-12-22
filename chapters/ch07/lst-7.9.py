# --8<-- [start:lst-7.9]
# src/agent/executor.py
from __future__ import annotations

async def execute_with_approval(
    plan: list[Step],
    state: AgentState,
) -> AgentState:
    """
    Execute a multi-step plan with human-in-the-loop approval.
    Rejection runs no steps. Each accepted write is conditional.
    A later conflict does not undo earlier writes.
    """
    # Phase 1: Generate proposal (no side effects)
    proposal = await generate_proposal(plan, state)
    
    # Phase 2: Request approval
    decision = await ask_human_sync(proposal, timeout_seconds=60)
    
    # A timeout (None) and a rejection both leave the state unchanged
    if decision is None or not decision.approved:
        logger.info(f"Proposal {proposal.proposal_id} was not approved")
        return state  # Return unchanged state
    
    # Freeze what is compared: a nested args dict can change in place later
    approved = proposal.model_copy(deep=True)
    if decision.proposal_hash != approved.content_hash:
        await audit_log.alert_mismatch(proposal, decision)
        raise PermissionError("Approval does not match the proposal content")
    
    # Log approval for audit trail
    await audit_log.record_approval(decision)
    
    # Phase 3: Execute the approved snapshot, never the live proposal
    for step in approved.steps:
        # The store compares the approved version and writes atomically.
        state = await execute_if_current(step, expected=step.before)
    
    return state
# --8<-- [end:lst-7.9]
