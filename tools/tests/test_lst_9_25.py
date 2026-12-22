"""lst-9.25 Merkle delta, offline with an in-memory table.

The published version is read per tenant and document and used for root, branches and
old IDs; branch hashes cover ordered (chunk_id, content_hash) plus the section; dirty
IDs come from the new tree; publication rechecks the version (StalePublisher).
"""
import asyncio
import hashlib
import sys
import types
from contextlib import asynccontextmanager
from pathlib import Path
from unittest.mock import patch

import pytest

pytest.importorskip("pydantic")
CH = Path(__file__).resolve().parents[2] / "chapters/ch09"


def load():
    ns = {"__name__": "m925"}
    with patch.dict(sys.modules, {"asyncpg": types.ModuleType("asyncpg")}):
        exec(compile((CH / "lst-9.25.py").read_text(), "9.25", "exec"), ns)
    return ns


class Table:
    """rows: (tenant, doc, document_hash, path tuple) -> (node_hash, chunk_ids)."""

    def __init__(self):
        self.rows = {}

    @asynccontextmanager
    async def acquire(self):
        yield self

    def _root(self, t, d):
        return [(k, v) for k, v in self.rows.items() if k[:2] == (t, d) and k[3] == ()]

    async def fetchrow(self, sql, t, d, path):
        assert "document_hash = " not in sql  # the root is found by tenant and document
        hit = self._root(t, d)
        return dict(document_hash=hit[0][0][2], node_hash=hit[0][1][0]) if hit else None

    async def fetch(self, sql, t, d, h):
        rows = [(k, v) for k, v in self.rows.items() if k[:3] == (t, d, h)]
        if "node_path, node_hash" in sql:
            return [dict(node_path=list(k[3]), node_hash=v[0]) for k, v in rows if len(k[3]) == 1]
        return [dict(chunk_ids=v[1]) for k, v in rows if v[1] is not None]

    async def fetchval(self, sql, t, d, path):
        hit = self._root(t, d)
        return hit[0][0][2] if hit else None

    async def execute(self, sql, *args):
        if sql.startswith("DELETE"):
            t, d = args
            self.rows = {k: v for k, v in self.rows.items() if k[:2] != (t, d)}

    async def executemany(self, sql, rows):
        for t, d, h, path, node_hash, ids, _ in rows:
            self.rows[(t, d, h, tuple(path))] = (node_hash, ids)


def chunk(section, text, num):
    h = hashlib.sha256(text.encode()).hexdigest()
    return dict(section_id=section, content_hash=h, chunk_id=f"t:d:{h[:16]}:{num}")


A, B = chunk("A", "one", 1), chunk("B", "two", 1)
CASES = {
    "unchanged": [A, B],
    "new-section": [A, B, chunk("C", "new", 1)],
    "edit": [chunk("A", "edited", 1), B],
    "shifted-duplicate": [A, chunk("A", "two", 1), chunk("B", "two", 2)],
    "removal": [B],
    "rename": [dict(A, section_id="C"), B],
}


async def published(ns, table, chunks, doc_hash):
    d = ns["MerkleDeltaDetector"](table)
    _, _, _, tree = await d.detect_delta("t", "d", doc_hash, chunks)
    await d._store_merkle_tree(table, "t", "d", doc_hash, tree)
    return d


def ids(items):
    return {c["chunk_id"] for c in items}


@pytest.mark.parametrize("new_hash", ["h2", "h1"])  # a changed and an equal document hash
@pytest.mark.parametrize("name", list(CASES))
def test_no_chunk_is_lost_and_work_comes_from_dirty_branches(name, new_hash):
    ns, table = load(), Table()

    async def go():
        d = await published(ns, table, [A, B], "h1")
        return await d.detect_delta("t", "d", new_hash, CASES[name])

    process, keep, delete, tree = asyncio.run(go())
    new, old = CASES[name], [A, B]
    assert set(keep) | ids(process) == ids(new) and not set(keep) & ids(process)
    assert set(keep) <= ids(old)  # every preserved vector exists under that ID
    assert set(delete) == ids(old) - ids(new)
    if name == "unchanged":
        assert not process and tree is None
    else:
        assert process or delete
        assert next(n for n in tree if n.path == []).base_hash == "h1"
    if name == "shifted-duplicate":
        assert chunk("B", "two", 2) in process


def test_publish_then_redetect_is_unchanged():
    ns, table = load(), Table()

    async def go():
        d = await published(ns, table, [A, B], "h1")
        _, _, _, tree = await d.detect_delta("t", "d", "h2", CASES["edit"])
        await d._store_merkle_tree(table, "t", "d", "h2", tree)
        assert {k[2] for k in table.rows} == {"h2"}  # the old version's rows are gone
        return await d.detect_delta("t", "d", "h2", CASES["edit"])

    assert asyncio.run(go())[0] == []


def test_a_stale_publisher_is_refused_and_writes_nothing():
    ns, table = load(), Table()

    async def go():
        d = await published(ns, table, [A, B], "h1")
        _, _, _, mine = await d.detect_delta("t", "d", "h2", CASES["edit"])
        _, _, _, theirs = await d.detect_delta("t", "d", "h3", CASES["new-section"])
        await d._store_merkle_tree(table, "t", "d", "h3", theirs)
        before = dict(table.rows)
        with pytest.raises(ns["StalePublisher"]):
            await d._store_merkle_tree(table, "t", "d", "h2", mine)
        assert table.rows == before

    asyncio.run(go())


def test_two_first_publishers_of_a_new_document_cannot_both_win():
    ns, table = load(), Table()

    async def go():
        d = ns["MerkleDeltaDetector"](table)
        _, _, _, first = await d.detect_delta("t", "d", "h1", [A, B])
        _, _, _, second = await d.detect_delta("t", "d", "h2", [A])
        await d._store_merkle_tree(table, "t", "d", "h1", first)
        with pytest.raises(ns["StalePublisher"]):
            await d._store_merkle_tree(table, "t", "d", "h2", second)

    asyncio.run(go())
