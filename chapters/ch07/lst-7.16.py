# --8<-- [start:lst-7.16]
# src/agent/graph/human_node.py
from __future__ import annotations
from typing import Any
from pydantic import BaseModel
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver


class HumanInterruptSignal(Exception):
    """Control signal: suspend the run until a human decides."""


class ProposalContext(BaseModel):
    action: Any
    reasoning: Any
    retrieved_docs: Any
    confidence_signals: Any
    estimated_cost: Any
    risk_level: Any
    workflow_id: str
    tenant_id: str
    content_hash: str


def create_human_approval_node(human_tool: HumanTool):
    """
    Factory for creating a human approval node in the graph.
    """
    
    async def human_approval_node(state: AgentState) -> dict:
        """
        A graph node that pauses execution and requests human judgment.
        
        This node:
        1. Constructs the proposal from current state
        2. Calls the HumanTool (may raise HumanInterruptSignal)
        3. Updates state with the human's decision
        4. Routes to next node based on approval/rejection
        
        If HumanInterruptSignal is raised, the graph executor:
        - Catches it at the top level
        - Checkpoints current state to durable storage
        - Terminates this execution
        - Waits for webhook to trigger resumption
        """
        # Build the proposal from agent's current reasoning
        proposal = ProposalContext(
            action=state.proposed_action,
            reasoning=state.reasoning_trace,
            retrieved_docs=state.context,
            confidence_signals=state.confidence_signals,
            estimated_cost=state.estimated_cost,
            risk_level=state.risk_level,
            workflow_id=state.run_id,
            tenant_id=state.tenant_id, content_hash=state.content_hash,
        )
        
        try:
            # Invoke the human (this may raise HumanInterruptSignal)
            decision = await human_tool.execute(proposal)
            
            # If we reach here, the human has responded
            
            # Log for observability (Chapter 31)
            entry = {
                "node": "human_approval",
                "decision": decision.model_dump(),
                "timestamp": decision.decided_at.isoformat(),
            }
            
            # LangGraph saves only what a node returns, so trace is returned too.
            # If your trace field has an append reducer, return [entry] alone.
            return {"human_decision": decision, "approved": decision.approved,
                    "trace": [*state.trace, entry]}
        
        except HumanInterruptSignal as interrupt:
            # This is NOT an error—it's a control signal
            # The run stops; resume from the last checkpoint
            raise interrupt
    
    return human_approval_node


# Usage in graph construction
def build_graph(human_tool: HumanTool, pool) -> StateGraph:
    graph = StateGraph(AgentState)
    
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("reason", reasoning_node)
    graph.add_node("human_approval", create_human_approval_node(human_tool))
    graph.add_node("execute", execution_node)
    
    # Conditional edge: a mandatory review always reaches a person
    def route_after_reason(state: AgentState) -> str:
        if state.mandatory_review:  # set by a hard risk rule, as in Listing 7.4
            return "human_approval"
        # Listing 7.1 returns a pair (escalate, reason); the pair itself is always true
        # 0.4 sends any split between five samples to a person. Listing 7.1 has the
        # same default; it is set here so that you see this gate's limit. Set your own.
        escalate, _reason = should_escalate(
            state.confidence_signals, EscalationPolicy(max_entropy=0.4))
        return "human_approval" if escalate else "execute"
    
    graph.add_conditional_edges(
        "reason",
        route_after_reason,
        {
            "human_approval": "human_approval",
            "execute": "execute",
        },
    )
    
    # After human approval, route based on decision
    def route_after_human(state: AgentState) -> str:
        if state.approved:
            return "execute"
        else:
            return END  # Terminate if rejected
    
    graph.add_conditional_edges(
        "human_approval",
        route_after_human,
        {
            "execute": "execute",
            END: END,
        },
    )
    
    graph.set_entry_point("retrieve")
    graph.add_edge("retrieve", "reason")
    
    # CRITICAL: Use a durable checkpointer (not MemorySaver in production)
    # interrupt_before is not needed: the signal ends the invoke call, and the
    # caller treats that as the pause
    checkpointer = AsyncPostgresSaver(
        pool)  # durable: checkpoints survive a restart
    return graph.compile(checkpointer=checkpointer)
# --8<-- [end:lst-7.16]
