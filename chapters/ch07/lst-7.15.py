# --8<-- [start:lst-7.15]
# src/agent/storage/proposal_storage.py
from abc import ABC, abstractmethod
from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class PendingProposal(BaseModel):
    """Metadata for a pending human decision."""
    workflow_id: str
    notification_id: str
    created_at: datetime


class ProposalStorage(ABC):
    """
    Durable storage for human approval workflows.
    """
    
    @abstractmethod
    async def save_proposal(self, proposal: ProposalContext) -> None:
        """Persist a proposal awaiting human decision."""
        ...
    
    @abstractmethod
    async def get_proposal(
        self, tenant_id: str, workflow_id: str, proposal_hash: str
    ) -> Optional[ProposalContext]:
        """Read a saved proposal, so a decision can be checked before it is stored."""
        ...
    
    @abstractmethod
    async def get_pending_proposal(self, proposal: ProposalContext) -> Optional[PendingProposal]:
        """Check if this exact proposal is pending; one run may ask more than once."""
        ...
    
    @abstractmethod
    async def mark_pending(self, proposal: ProposalContext, notification_id: str) -> bool:
        """Set the pending mark if absent; True only for the caller that set it."""
        ...
    
    @abstractmethod
    async def clear_pending(self, proposal: ProposalContext) -> None:
        """Undo mark_pending and save_proposal after a failed notification."""
        ...
    
    @abstractmethod
    async def get_decision(
        self, proposal: ProposalContext
    ) -> Optional[HumanDecision]:
        """Retrieve the human's decision for this exact proposal if available."""
        ...
    
    @abstractmethod
    async def save_decision(
        self,
        tenant_id: str, workflow_id: str,
        decision: HumanDecision,
    ) -> None:
        """Record the human's decision once; the first write wins (called by webhook handler)."""
        ...


class RedisProposalStorage(ProposalStorage):
    """
    Redis-backed storage with TTL for time-bounded decisions.
    """
    
    def __init__(self, redis_client, ttl_seconds: int = 86400):  # keep >= the run's deadline
        self.redis = redis_client
        self.ttl = ttl_seconds
    
    def _key(self, kind: str, proposal: ProposalContext) -> str:
        return f"{kind}:{proposal.tenant_id}:{proposal.workflow_id}:{proposal.content_hash}"
    
    async def save_proposal(self, proposal: ProposalContext) -> None:
        key = self._key("proposal", proposal)
        if not await self.redis.set(
            key,
            proposal.model_dump_json(),
            ex=self.ttl,
            nx=True,
        ):
            raise ValueError("proposal already stored")
    
    async def get_proposal(
        self, tenant_id: str, workflow_id: str, proposal_hash: str
    ) -> Optional[ProposalContext]:
        key = f"proposal:{tenant_id}:{workflow_id}:{proposal_hash}"
        data = await self.redis.get(key)
        if data:
            return ProposalContext.model_validate_json(data)
        return None
    
    async def get_pending_proposal(self, proposal: ProposalContext) -> Optional[PendingProposal]:
        key = self._key("pending", proposal)
        data = await self.redis.get(key)
        if data:
            return PendingProposal.model_validate_json(data)
        return None
    
    async def mark_pending(self, proposal: ProposalContext, notification_id: str) -> bool:
        key = self._key("pending", proposal)
        pending = PendingProposal(
            workflow_id=proposal.workflow_id,
            notification_id=notification_id,
            created_at=datetime.utcnow(),
        )
        return bool(await self.redis.set(key, pending.model_dump_json(), ex=self.ttl, nx=True))
    
    async def clear_pending(self, proposal: ProposalContext) -> None:
        await self.redis.delete(self._key("pending", proposal), self._key("proposal", proposal))
    
    async def get_decision(self, proposal: ProposalContext) -> Optional[HumanDecision]:
        key = self._key("decision", proposal)
        data = await self.redis.get(key)
        if data:
            return HumanDecision.model_validate_json(data)
        return None
    
    async def save_decision(
        self,
        tenant_id: str, workflow_id: str,
        decision: HumanDecision,
    ) -> None:
        key = f"decision:{tenant_id}:{workflow_id}:{decision.proposal_hash}"
        await self.redis.set(
            key,
            decision.model_dump_json(),
            ex=self.ttl,
            nx=True,  # set-if-absent: the first of deadline and click wins
        )
# --8<-- [end:lst-7.15]
