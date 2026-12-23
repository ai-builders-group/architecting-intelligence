"""A fresh item just below the similarity cut still reaches the blend (lst-11.15).

Each store used to be asked for only top_k items, by similarity alone. An item one rank
lower was never scored for its age, even when the blend would have put it first.
"""

import asyncio
import sys
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from types import ModuleType, SimpleNamespace

import pytest

LISTING = Path(__file__).resolve().parents[2] / "chapters/ch11/lst-11.15.py"
TOP_K = 3


@dataclass
class Event:
    name: str
    timestamp: datetime


@dataclass
class Batch:
    batch_id: str
    end_time: datetime


@pytest.fixture
def retriever_class(monkeypatch):
    # asyncpg is only named in an annotation of the listing
    monkeypatch.setitem(sys.modules, "asyncpg", ModuleType("asyncpg"))
    sys.modules["asyncpg"].Pool = object
    ns = {"__name__": "lst_11_15", "EventSignal": Event, "SignalBatch": Batch, "HotBuffer": object}
    exec(compile(LISTING.read_text(encoding="utf-8"), str(LISTING), "exec"), ns)
    return ns["StreamRetriever"]


def ranked(make, fresh_rank, count=40):
    """Items by falling similarity, all 55 minutes old except the one at `fresh_rank`."""
    now = datetime.now(UTC)
    return [
        (make(f"i{r}", now - timedelta(minutes=0 if r == fresh_rank else 55)), 0.90 - r * 0.001)
        for r in range(1, count + 1)
    ]


def search(retriever_class, hot=(), cold=(), top_k=TOP_K):
    asked = {}

    def hot_search(query, top_k, time_window_minutes):
        asked["hot"] = (top_k, time_window_minutes)
        return list(hot)[:top_k]

    async def fetch_cold(query, top_k, time_window_minutes):
        asked["cold"] = (top_k, time_window_minutes)
        return list(cold)[:top_k]

    r = retriever_class(SimpleNamespace(search=hot_search), None)
    r._fetch_cold = fetch_cold
    return asyncio.run(r.retrieve([1.0], top_k=top_k, time_window_minutes=60)), asked


def test_a_fresh_event_below_the_cut_comes_first(retriever_class):
    out, _ = search(retriever_class, hot=ranked(Event, TOP_K + 1))
    assert out[0][0].name == f"i{TOP_K + 1}"


def test_a_fresh_batch_below_the_cut_comes_first(retriever_class):
    out, _ = search(retriever_class, cold=ranked(Batch, TOP_K + 1))
    assert out[0][0].batch_id == f"i{TOP_K + 1}"


def test_the_caller_still_gets_top_k(retriever_class):
    out, asked = search(retriever_class, ranked(Event, 1), ranked(Batch, 1))
    assert len(out) == TOP_K
    assert [s for _, s in out] == sorted((s for _, s in out), reverse=True)
    assert asked["hot"] == asked["cold"] and asked["hot"][1] == 60


def test_few_items_are_no_problem(retriever_class):
    assert search(retriever_class)[0] == []
    assert len(search(retriever_class, hot=ranked(Event, 1, count=2))[0]) == 2
