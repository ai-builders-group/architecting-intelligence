"""Slack buttons bound to the displayed proposal (lst-7.17).

aiohttp is replaced by an in-memory session inside a private namespace (nothing is
written to sys.modules), so the test reads the exact message the notifier would post.
In the earlier listing the buttons carried only workflow_id and ProposalContext had no
content_hash. COMPANION_CH07_DIR points at another chapters/ch07.
"""

import asyncio
import os
from pathlib import Path

import pytest

CH = Path(
    os.environ.get("COMPANION_CH07_DIR") or Path(__file__).resolve().parents[2] / "chapters/ch07"
)


class _Resp:
    def __init__(self, sent, json):
        sent.append(json)

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    def raise_for_status(self):
        pass

    async def json(self):
        return {"ts": "1700000000.000100"}


class _Session:
    sent: list = []

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    def post(self, url, json):
        return _Resp(self.sent, json)


def load():
    src = (CH / "lst-7.17.py").read_text(encoding="utf-8")
    assert src.count("import aiohttp\n") == 1
    src = src.replace("import aiohttp\n", "")
    ns = {"__name__": "lst_7_17", "aiohttp": type("A", (), {"ClientSession": _Session})}
    exec(compile(src, str(CH / "lst-7.17.py"), "exec", dont_inherit=True), ns)
    return type("M", (), ns)


M = load()


def proposal(workflow_id="wf-1", content_hash="h-1"):
    fields = M.ProposalContext.__dataclass_fields__
    assert "content_hash" in fields and "tenant_id" in fields
    return M.ProposalContext(
        action="refund $420",
        risk_level="high",
        reasoning="policy 4",
        workflow_id=workflow_id,
        tenant_id="t-1",
        content_hash=content_hash,
    )


def buttons(p):
    _Session.sent.clear()
    sent = asyncio.run(M.SlackNotifier("https://hooks.invalid", "#ops").send_proposal(p, "unused"))
    assert sent == p.workflow_id  # an incoming webhook has no message timestamp
    (message,) = _Session.sent
    actions = next(b for b in message["blocks"] if b["type"] == "actions")
    return {e["action_id"]: e["value"] for e in actions["elements"]}


ACTIONS = ["approve", "reject"]


# A revised proposal in the same workflow gets a different button value.
@pytest.mark.parametrize("action", ACTIONS)
def test_value_changes_with_the_proposal(action):
    assert (
        buttons(proposal(content_hash="h-1"))[action]
        != buttons(proposal(content_hash="h-2"))[action]
    )


@pytest.mark.parametrize("action", ACTIONS)
def test_unchanged_proposal_resolves(action):
    shown = proposal()
    pending = proposal()  # loaded by the server, equal content
    assert M.resolve_click(buttons(shown)[action], pending) is pending


@pytest.mark.parametrize("action", ACTIONS)
def test_superseded_proposal_is_refused(action):
    ref = buttons(proposal(content_hash="h-1"))[action]
    with pytest.raises(M.StaleProposal):
        M.resolve_click(ref, proposal(content_hash="h-2"))


@pytest.mark.parametrize("action", ACTIONS)
def test_changed_workflow_is_refused(action):
    ref = buttons(proposal(workflow_id="wf-1"))[action]
    with pytest.raises(M.StaleProposal):
        M.resolve_click(ref, proposal(workflow_id="wf-2"))


@pytest.mark.parametrize("ref", ["wf-1", "wf-1:", ":h-1", ""])
def test_missing_binding_is_refused(ref):
    with pytest.raises(M.StaleProposal):
        M.resolve_click(ref, proposal())


@pytest.mark.parametrize("action", ACTIONS)
def test_nothing_pending_is_refused(action):
    with pytest.raises(M.StaleProposal):
        M.resolve_click(buttons(proposal())[action], None)


def test_the_server_copy_is_returned_not_the_click():
    pending = proposal()
    resolved = M.resolve_click("wf-1:h-1", pending)
    assert resolved is pending and resolved.tenant_id == "t-1"
