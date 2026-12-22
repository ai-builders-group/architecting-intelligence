"""One similarity scale across the hot and cold tiers (lst-11.13, lst-11.15).

The formula test evaluates the listings' own `similarity` and `final_score` expressions:
with equal-age unit vectors the blend must keep the cosine order. The earlier hot tier
returned 1 / (1 + squared L2), so a hot .80 cosine scored below a cold .75. The faiss
test runs the real hot buffer on vectors that are not unit length.
COMPANION_CH11_DIR points at another chapters/ch11.
"""

import ast
import hashlib
import math
import os
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path

import pytest

CH = Path(
    os.environ.get("COMPANION_CH11_DIR") or Path(__file__).resolve().parents[2] / "chapters/ch11"
)
HOT, COLD = [(CH / f"lst-11.{n}.py").read_text(encoding="utf-8") for n in (13, 15)]


def expression(text, name):
    (node,) = [
        n.value
        for n in ast.walk(ast.parse(text))
        if isinstance(n, ast.Assign)
        and isinstance(n.targets[0], ast.Name)
        and n.targets[0].id == name
    ]
    return compile(ast.Expression(node), name, "eval")


HOT_SIM, BLEND = expression(HOT, "similarity"), expression(COLD, "final_score")


def blend(sim, alpha=0.6):
    return eval(
        BLEND,
        {"__builtins__": {}},
        {"self": type("P", (), {"alpha": alpha}), "sim_score": sim, "time_score": 1.0},
    )


def hot_score(cos):
    """Unit query (1, 0) and unit vector at cosine `cos`: squared L2 is 2 - 2cos."""
    dist = (1 - cos) ** 2 + (1 - cos * cos)
    return eval(HOT_SIM, {"__builtins__": {}}, {"dist": dist})


def test_cold_tier_returns_cosine():
    assert "1 - (representative_embedding <=> $1::real[]::vector) AS similarity" in COLD


# Equal age: the blend ranks hot and cold by cosine, both ways round.
@pytest.mark.parametrize("hot_cos,cold_cos", [(0.80, 0.75), (0.80, 0.70), (0.75, 0.80), (0.9, 0.9)])
def test_blend_keeps_cosine_order(hot_cos, cold_cos):
    h, c = blend(hot_score(hot_cos)), blend(cold_cos)
    assert math.isclose(hot_score(hot_cos), hot_cos, abs_tol=1e-9)
    if hot_cos == cold_cos:
        assert math.isclose(h, c, abs_tol=1e-9)
    else:
        assert (h > c) == (hot_cos > cold_cos)


@dataclass
class Event:
    event_id: str
    embedding: list
    timestamp: datetime = field(default_factory=lambda: datetime.now(UTC))

    def content_hash(self):
        return hashlib.sha256(self.event_id.encode()).hexdigest()


def test_hot_buffer_returns_clamped_cosine():
    pytest.importorskip("faiss")
    np = pytest.importorskip("numpy")
    ns = {"__name__": "lst_11_13", "EventSignal": Event}
    exec(compile(HOT, str(CH / "lst-11.13.py"), "exec", dont_inherit=True), ns)
    buf = ns["HotBuffer"](dimension=2, max_size=10)
    vectors = {"near": [3.0, 1.0], "far": [0.5, 2.0], "opposite": [-4.0, -0.1]}
    for name, vec in vectors.items():
        assert buf.add(Event(name, vec))
    query = [2.0, 0.0]  # not unit length either
    got = {e.event_id: s for e, s in buf.search(query, top_k=3)}
    q = np.array(query) / np.linalg.norm(query)
    for name, vec in vectors.items():
        cos = float(q @ (np.array(vec) / np.linalg.norm(vec)))
        assert got[name] == pytest.approx(min(max(cos, 0.0), 1.0), abs=1e-5)
    assert got["near"] > got["far"] > got["opposite"] == 0.0
