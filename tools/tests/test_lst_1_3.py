"""lst-1.3 strict confidence and lst-1.5 NaN fails closed, offline."""
import math
import sys
import types
from pathlib import Path
from unittest.mock import patch

import pytest

pytest.importorskip("pydantic")
pytest.importorskip("numpy")  # loaded once, before patch.dict, so 1.5 can import it
CH = Path(__file__).resolve().parents[2] / "chapters/ch01"


def run(name, **mods):
    ns = {"__name__": f"m{name}"}
    with patch.dict(sys.modules, mods):
        exec(compile((CH / f"lst-{name}.py").read_text(), name, "exec"), ns)
    return ns


@pytest.mark.parametrize("bad", [True, False, "0.9"])
def test_confidence_rejects_bool_and_string(bad):
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        run("1.3")["StochasticResult"](confidence_score=bad)


def test_confidence_rejects_json_true():
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        run("1.3")["StochasticResult"].model_validate_json('{"confidence_score": true}')


@pytest.mark.parametrize("ok", [0.9, 1, 0])
def test_confidence_accepts_numbers_in_range(ok):
    assert run("1.3")["StochasticResult"](confidence_score=ok).confidence_score == ok


def semantic(value):
    st = types.ModuleType("sentence_transformers")
    st.SentenceTransformer = lambda name: None
    ns = run("1.5", sentence_transformers=st)
    ns["semantic_similarity"] = lambda a, b: value
    return ns["assert_semantic_match"]


def test_nan_similarity_fails_closed():
    with pytest.raises(AssertionError, match="nan"):
        semantic(math.nan)("a", "b")


def test_similarity_at_and_below_the_threshold():
    semantic(0.85)("a", "b")
    with pytest.raises(AssertionError):
        semantic(0.84)("a", "b")
