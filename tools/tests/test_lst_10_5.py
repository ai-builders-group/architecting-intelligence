"""lst-10.5 with lst-10.1, 10.3 and 10.4 over a fake pool: no service, no network, no model call."""
import asyncio
import sys
import types
from pathlib import Path

import pytest

CH = Path(__file__).resolve().parents[2] / "chapters/ch10"


@pytest.fixture
def m():
    kept = sys.modules.get("asyncpg")
    sys.modules["asyncpg"] = types.SimpleNamespace(Pool=object)
    ns = types.ModuleType("joined10")
    sys.modules["joined10"] = ns
    try:
        for n in ("10.1", "10.3", "10.4", "10.5"):
            f = CH / f"lst-{n}.py"
            exec(compile(f.read_text(), str(f), "exec"), ns.__dict__)
    finally:
        sys.modules.pop("asyncpg") if kept is None else sys.modules.__setitem__("asyncpg", kept)
    return ns


DOCS = {"a": ["d1", "d2"], "b": ["d3"], "none": []}


class Pool:
    """Answers lst-10.3's two queries from DOCS, by the tenant it is given."""
    def __init__(self): self.log = []
    def acquire(self): return self
    async def __aenter__(self): return self
    async def __aexit__(self, *a): return False
    async def fetch(self, sql, *p):
        child = "child_chunks" in sql
        tenant = p[2] if child else p[1]
        self.log.append((tenant, p[1] if child else None))
        if child:
            return [dict(chunk_id=d, parent_id=d, content=d, embedding=[0.0], position=0, metadata={}) for d in DOCS[tenant]]
        return [dict(document_id=d, content=f"text {d}", summary=None, source_uri="s", ingested_at="2026-01-01T00:00:00Z", chunk_ids=[]) for d in DOCS[tenant] if d in p[0]]


def ask(m, tenant="a", **kw):
    pool = Pool()
    return asyncio.run(m.corrective_rag_pipeline("q", m.DenseRetriever(pool), tenant_id=tenant, **kw)), pool


@pytest.mark.parametrize("tenant", ["a", "b"])
def test_it_runs_with_lst_10_3_for_one_tenant(m, tenant):
    got, pool = ask(m, tenant)
    assert [d.document_id for d in got.documents] == DOCS[tenant] and got.strategy == "crag_filtered"
    assert pool.log == [(tenant, 10), (tenant, None)]


def test_the_tenant_is_required(m):
    with pytest.raises(TypeError, match="tenant_id"):
        asyncio.run(m.corrective_rag_pipeline("q", m.DenseRetriever(Pool())))


def test_no_document_raises(m):
    with pytest.raises(m.NoRelevantDocumentsError):
        ask(m, "none")


def test_below_the_threshold_raises(m):
    with pytest.raises(m.NoRelevantDocumentsError):
        ask(m, relevance_threshold=0.93)


def test_only_relevant_documents_stay(m, monkeypatch):
    async def grade(query, document):
        g = m.RelevanceGrade.RELEVANT if document == "text d2" else m.RelevanceGrade.AMBIGUOUS
        return m.GraderResult(reasoning="r", grade=g, confidence=0.9)
    monkeypatch.setattr(m, "grade_retrieval", grade)
    assert [d.document_id for d in ask(m)[0].documents] == ["d2"]


@pytest.mark.parametrize("bad", ["", None, 7, ["a"]])
def test_a_tenant_that_is_not_a_non_empty_string_is_refused(m, bad):
    pool = Pool()
    with pytest.raises(ValueError, match="tenant_id must be a non-empty string"):
        asyncio.run(m.corrective_rag_pipeline("q", m.DenseRetriever(pool), tenant_id=bad))
    assert pool.log == []


def test_the_tenant_is_keyword_only(m):
    with pytest.raises(TypeError):
        asyncio.run(m.corrective_rag_pipeline("q", m.DenseRetriever(Pool()), 0.7, "a"))


def test_the_third_position_is_still_the_threshold(m):
    with pytest.raises(m.NoRelevantDocumentsError):
        asyncio.run(m.corrective_rag_pipeline("q", m.DenseRetriever(Pool()), 0.93, tenant_id="a"))
