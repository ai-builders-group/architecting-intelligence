"""lst-9.38 with lst-9.41 over a fake index and lock: no service, no network, no model call."""
import asyncio
import enum
import hashlib
import types
from pathlib import Path

import pytest

CH = Path(__file__).resolve().parents[2] / "chapters/ch09"
MODES = ["EVENTUAL", "STRONG"]


@pytest.fixture
def m():
    ns = types.ModuleType("joined941")
    ns.DistributedLock = object
    ns.ConsistencyLevel = enum.Enum("ConsistencyLevel", MODES)
    for n in ("9.38", "9.41"):
        f = CH / f"lst-{n}.py"
        exec(compile(f.read_text(), str(f), "exec"), ns.__dict__)
    return ns


class Lock:
    def __init__(self): self.held = {}

    async def acquire(self, key, token, ttl): return self.held.setdefault(key, token) == token

    async def release(self, key, token):
        if self.held.get(key) == token: del self.held[key]


class World:
    """An index with two shards, A and B, and one cache in front of it. The caller is in 'sales' and passes shard B."""
    def __init__(self, m, mode):
        self.m, self.mode, self.searches, self.gate, self.down = m, m.ConsistencyLevel[mode], 0, None, False
        self.docs = {"a1": ["A", "text a1", ["sales"]], "b1": ["B", "text b1", ["sales"]], "b2": ["B", "text b2", ["hr"]]}
        self.cache = m.HybridLongContextRetriever(self, Lock())

    async def retrieve_with_parent_expansion(self, query, tenant_id, top_k, filters=None, *, acl_groups):
        self.searches += 1
        self.filters = filters
        found = [types.SimpleNamespace(content=c) for s, c, g in self.docs.values()
                 if set(g) & set(acl_groups) and (not filters or filters["domain"] == s)]
        if self.down: raise ConnectionError("the search is down")
        if self.gate: await self.gate.wait()
        return types.SimpleNamespace(documents=found)

    def version(self):
        return self.m.compute_merkle_root(
            [{"document_id": i, "domain": s, "content": c, "acl_groups": g} for i, (s, c, g) in self.docs.items()])

    async def ask(self, version=None):
        return await self.cache.retrieve_with_cache(
            "q", version or self.version(), "B", "t", ["sales"], consistency_level=self.mode)


def edit(d): d["b1"][1] = "new text b1"
def delete(d): del d["b1"]
def regroup(d): d["b1"][2] = ["hr"]
def swap_groups(d): d["b1"][2], d["b2"][2] = d["b2"][2], d["b1"][2]
def empty_own_shard(d): del d["b1"], d["b2"]


CHANGES = [edit, delete, regroup, swap_groups, empty_own_shard]


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("change", CHANGES, ids=lambda c: c.__name__)
def test_a_change_reaches_the_next_request(m, mode, change):
    async def go():
        w = World(m, mode)
        before, _ = await w.ask()
        assert (await w.ask()) == (before, True)
        change(w.docs)
        after, cached = await w.ask()
        assert not cached and "text b1" in before and "text a1" not in before
        assert after == "\n\n---\n\n".join(
            f"[Document {i}]\n{c}" for i, c in enumerate((c for s, c, g in w.docs.values() if s == "B" and "sales" in g), 1))
        assert (await w.ask()) == (after, True)
    asyncio.run(go())


@pytest.mark.parametrize("mode", MODES)
def test_an_unchanged_corpus_is_searched_once(m, mode):
    async def go():
        w = World(m, mode)
        assert [(await w.ask())[1] for _ in range(3)] == [False, True, True] and w.searches == 1
        assert w.filters == {"domain": "B"}      # the shard limits the search
    asyncio.run(go())


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("change", [edit, delete, regroup], ids=lambda c: c.__name__)
def test_a_refresh_still_running_during_the_change(m, mode, change, monkeypatch):
    async def go():
        w = World(m, mode)
        w.gate, sleep = asyncio.Event(), asyncio.sleep

        async def poll(_):          # the first poll of the waiting request lets the running search finish
            w.gate.set()
            for _ in range(20): await sleep(0)
        monkeypatch.setattr(asyncio, "sleep", poll)
        running = asyncio.create_task(w.ask())
        await sleep(0)
        assert w.searches == 1 and not w.gate.is_set()
        change(w.docs)
        waiting, _ = await w.ask()
        await running
        assert "[Document 1]\ntext b1" not in waiting
        assert "[Document 1]\ntext b1" not in (await w.ask())[0]
    asyncio.run(go())


def test_what_the_readme_says_about_invalidate_shard(m):
    async def go(mode):
        w = World(m, mode)
        await w.ask()
        regroup(w.docs)
        await w.cache.invalidate_shard("B")
        w.down = True
        out = []
        for _ in range(2):
            try: out.append("text b1" in (await w.ask())[0])
            except ConnectionError: out.append("raised")
            await asyncio.sleep(0)
        w.down = False
        w.cache.cache.clear()
        return out + ["text b1" in (await w.ask())[0]]
    loop = asyncio.new_event_loop()
    loop.set_exception_handler(lambda *a: None)      # the failed background refresh
    try:
        assert loop.run_until_complete(go("EVENTUAL")) == [True, True, False]
        assert loop.run_until_complete(go("STRONG")) == ["raised", "raised", False]
    finally:
        loop.close()


def test_without_groups_the_hashes_stay_as_they_were(m):
    docs = [{"document_id": i, "domain": "A", "content": c} for i, c in (("x", "one"), ("y", "two"))]
    h = lambda s: hashlib.sha256(s.encode()).hexdigest()
    v = m.compute_merkle_root(docs)
    shard = h("".join(sorted((h("one"), h("two")))))
    assert (v.shard_hashes, v.root_hash) == ({"A": shard}, h(shard))
    assert m.compute_merkle_root([{**d, "acl_groups": []} for d in docs]).root_hash == v.root_hash
    grouped = m.compute_merkle_root([{**d, "acl_groups": ["b", "a", "a"]} for d in docs])
    assert grouped.document_hashes == v.document_hashes and grouped.root_hash != v.root_hash
    assert grouped.root_hash == m.compute_merkle_root([{**d, "acl_groups": ["a", "b"]} for d in docs]).root_hash
