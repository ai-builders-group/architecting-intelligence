"""lst-5.19 first save and version check, on SQLite through SQLAlchemy: no Postgres server.

Two first writers of one execution_id: exactly one succeeds. A later writer holding a stale
version is rejected. SQLite stands in for Postgres here; the SQL in the listing is portable.
"""
import os
import threading
from datetime import UTC, datetime
from pathlib import Path

import pytest

pytest.importorskip("sqlalchemy")
pytest.importorskip("pydantic")
from sqlalchemy import text  # noqa: E402

DEFAULT = Path(__file__).resolve().parents[2] / "chapters/ch05/lst-5.19.py"
LISTING = Path(os.environ.get("LST_5_19") or DEFAULT)

DDL = """CREATE TABLE checkpoints (
    execution_id TEXT PRIMARY KEY, trace_id TEXT, created_at TEXT, updated_at TEXT, state TEXT,
    current_node TEXT, is_complete BOOLEAN, requires_human BOOLEAN, version INTEGER NOT NULL)"""


class _Result:
    """Rows fetched up front, as psycopg buffers them; rowcount = rows RETURNING gave back."""

    def __init__(self, res):
        self._rows = res.fetchall() if res.returns_rows else []
        self.rowcount = len(self._rows) if res.returns_rows else res.rowcount

    def fetchone(self):
        return self._rows.pop(0) if self._rows else None


class _Conn:
    def __init__(self, conn):
        self._c = conn

    def execute(self, *a, **k):
        return _Result(self._c.execute(*a, **k))

    def commit(self):
        self._c.commit()

    def rollback(self):
        self._c.rollback()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self._c.__exit__(*exc)


class Buffered:
    """SQLite cannot commit while a RETURNING cursor is open; Postgres drivers buffer the rows."""

    def __init__(self, engine):
        self._e = engine

    def connect(self):
        return _Conn(self._e.connect().__enter__())

    def __getattr__(self, name):
        return getattr(self._e, name)


@pytest.fixture
def mod(tmp_path):
    ns = {"__name__": "lst_5_19"}
    exec(compile(LISTING.read_text(), str(LISTING), "exec"), ns)
    cp = ns["PostgresCheckpointer"](f"sqlite:///{tmp_path / 'cp.db'}")
    with cp.engine.begin() as conn:
        conn.execute(text(DDL))
    cp.engine = Buffered(cp.engine)
    ns["cp"] = cp
    return ns


def state(ns, node="start"):
    now = datetime.now(UTC)
    meta = ns["StateMetadata"](execution_id="X", trace_id="t", created_at=now, updated_at=now)
    return ns["AgentState"](metadata=meta, current_node=node)


def version(ns):
    with ns["cp"].engine._e.connect() as conn:
        q = "SELECT version, current_node FROM checkpoints WHERE execution_id='X'"
        return conn.execute(text(q)).fetchone()


def test_two_first_writers_one_wins(mod):
    """With an upsert, the second first save would overwrite and return 2."""
    assert mod["cp"].save(state(mod, "worker-a"), None) == 1
    with pytest.raises(mod["OptimisticLockError"]):
        mod["cp"].save(state(mod, "worker-b"), None)
    assert tuple(version(mod)) == (1, "worker-a")


def test_two_first_writers_threads(mod):
    """Same race with two threads released together: one success, one OptimisticLockError."""
    gate, out = threading.Barrier(2), []

    def run(name):
        gate.wait()
        try:
            out.append(("ok", mod["cp"].save(state(mod, name), None)))
        except mod["OptimisticLockError"]:
            out.append(("lock", None))

    ts = [threading.Thread(target=run, args=(n,)) for n in ("a", "b")]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert sorted(k for k, _ in out) == ["lock", "ok"]
    assert version(mod)[0] == 1


def test_stale_later_writer_rejected(mod):
    """Control: a writer still holding version 1 loses to version 2."""
    assert mod["cp"].save(state(mod, "a"), None) == 1
    assert mod["cp"].save(state(mod, "b"), 1) == 2
    with pytest.raises(mod["OptimisticLockError"]):
        mod["cp"].save(state(mod, "stale"), 1)
    assert tuple(version(mod)) == (2, "b")


def test_loser_reloads_and_continues(mod):
    """After the duplicate-key rejection the loser reloads and saves on the current version."""
    mod["cp"].save(state(mod, "a"), None)
    with pytest.raises(mod["OptimisticLockError"]):
        mod["cp"].save(state(mod, "b"), None)
    current = version(mod)[0]
    assert mod["cp"].save(state(mod, "b"), current) == current + 1
