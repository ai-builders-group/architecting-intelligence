# --8<-- [start:lst-7.17]
# src/agent/notifiers/slack.py
import aiohttp
from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class ProposalContext:
    action: str
    risk_level: str
    reasoning: str
    workflow_id: str
    tenant_id: str
    content_hash: str  # hash of the proposal the approver sees (Listing 7.13)
    estimated_cost: float | None = None

class StaleProposal(Exception):
    """The click does not match the proposal pending now: refuse it."""

def proposal_ref(proposal: ProposalContext) -> str:
    """Button value: a reference to the displayed proposal, never authority."""
    return f"{proposal.workflow_id}:{proposal.content_hash}"

def resolve_click(ref: str, pending: ProposalContext | None) -> ProposalContext:
    """Slack handler must call this after its signature and approver checks."""
    # `pending` comes from your store for the tenant and workflow, never from
    # the click: the click counts only for the exact proposal still pending.
    workflow_id, _, content_hash = ref.rpartition(":")
    if pending is None or not (workflow_id and content_hash):
        raise StaleProposal("no pending proposal bound to this click")
    if (workflow_id, content_hash) != (pending.workflow_id, pending.content_hash):
        raise StaleProposal("proposal superseded or from another workflow")
    return pending

class HumanNotifier(ABC):
    @abstractmethod
    async def send_proposal(
        self,
        proposal: ProposalContext,
        callback_url: str,
    ) -> str:
        ...

class SlackNotifier(HumanNotifier):
    """
    Sends approval requests to a Slack channel via webhook.
    """
    
    def __init__(self, webhook_url: str, channel: str):
        self.webhook_url = webhook_url
        self.channel = channel
    
    async def send_proposal(
        self,
        proposal: ProposalContext,
        callback_url: str,
    ) -> str:
        """
        Post an interactive Slack message with Approve/Reject buttons.
        """
        message = {
            "channel": self.channel,
            "text": f"🤖 Agent Approval Request: {proposal.action}",
            "blocks": [
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": (
                            f"*Proposed Action:* {proposal.action}\n"
                            f"*Risk Level:* {proposal.risk_level.upper()}\n"
                            f"*Estimated Cost:* ${proposal.estimated_cost or 0:.2f}\n\n"
                            f"*Reasoning:*\n{proposal.reasoning}"
                        ),
                    },
                },
                {
                    "type": "actions",
                    "elements": [
                        {
                            "type": "button",
                            "text": {"type": "plain_text", "text": "✅ Approve"},
                            "style": "primary",
                            "value": proposal_ref(proposal),
                            "action_id": "approve",
                        },
                        {
                            "type": "button",
                            "text": {"type": "plain_text", "text": "❌ Reject"},
                            "style": "danger",
                            "value": proposal_ref(proposal),
                            "action_id": "reject",
                        },
                    ],
                },
            ],
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(self.webhook_url, json=message) as resp:
                resp.raise_for_status()
                # An incoming webhook answers plain "ok", with no timestamp
                return proposal.workflow_id
# --8<-- [end:lst-7.17]
