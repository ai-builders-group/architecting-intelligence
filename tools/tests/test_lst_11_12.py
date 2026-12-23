"""An event or batch without a time zone is refused when it is made (lst-11.12).

It used to be accepted. The first search that met it then stopped with a TypeError, because
Python can't subtract a time without a zone from one with a zone.
"""

import runpy
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path

import pytest
from pydantic import ValidationError

LISTING = Path(__file__).resolve().parents[2] / "chapters/ch11/lst-11.12.py"
ZONED = datetime(2026, 1, 1, 12, tzinfo=UTC)
NAIVE = datetime(2026, 1, 1, 12)


@pytest.fixture(scope="module")
def schemas():
    return runpy.run_path(str(LISTING))


def event(schemas, timestamp):
    return schemas["EventSignal"](
        event_id="e1", timestamp=timestamp, source="s", event_type="log", content="c"
    )


def batch(schemas, start, end):
    return schemas["SignalBatch"](
        batch_id="b1", start_time=start, end_time=end, event_count=1, summary="s",
        representative_embedding=[1.0], sample_events=["e1"],
    )  # fmt: skip


@pytest.mark.parametrize("timestamp", [NAIVE, "2026-01-01T12:00:00"])
def test_an_event_without_a_zone_is_refused(schemas, timestamp):
    with pytest.raises(ValidationError, match="timezone"):
        event(schemas, timestamp)


@pytest.mark.parametrize("start,end", [(NAIVE, ZONED), (ZONED, NAIVE)])
def test_a_batch_without_a_zone_is_refused(schemas, start, end):
    with pytest.raises(ValidationError, match="timezone"):
        batch(schemas, start, end)


@pytest.mark.parametrize(
    "timestamp",
    [
        ZONED,
        "2026-01-01T12:00:00Z",
        "2026-01-01T14:00:00+02:00",
        ZONED.astimezone(timezone(timedelta(hours=-5))),
    ],
)
def test_any_zone_works_and_keeps_the_instant(schemas, timestamp):
    e = event(schemas, timestamp)
    assert e.timestamp == ZONED
    assert datetime.now(UTC) - e.timestamp > timedelta(0)
    assert len(e.content_hash()) == 64


def test_a_batch_with_zones_works(schemas):
    assert batch(schemas, ZONED, ZONED).end_time == ZONED
