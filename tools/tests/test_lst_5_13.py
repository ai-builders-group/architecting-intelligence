"""The reflection loop of lst-5.11 to 5.14, with scripted replies in place of the model: no network."""
import sys
import types
from pathlib import Path
from types import SimpleNamespace

import pytest

CH = Path(__file__).resolve().parents[2] / "chapters/ch05"


def load():
    """Each listing in its own namespace, as the page's separate files; each node sees 5.11's classes."""
    kept = sys.modules.get("openai")
    sys.modules["openai"] = types.SimpleNamespace(
        OpenAI=lambda: None, LengthFinishReasonError=type("LengthFinishReasonError", (Exception,), {}))
    base = {}
    try:
        spaces = {}
        for n in ("5.11", "5.12", "5.13", "5.14"):
            ns = {"__name__": f"m{n}", **({k: base[k] for k in ("ReflectionState", "Critique")} if base else {})}
            exec(compile((CH / f"lst-{n}.py").read_text(), n, "exec"), ns)
            base = base or ns
            spaces[n] = ns
    finally:
        sys.modules.pop("openai") if kept is None else sys.modules.__setitem__("openai", kept)
    return spaces


def fmt(task):
    """The caller supplies the output format; these tests ask for JSON when the task says so."""
    return "json" if "json" in task else "text"


USAGE = SimpleNamespace(total_tokens=2, prompt_tokens=1, completion_tokens=1)


def reply(**kw):
    msg = SimpleNamespace(**{"refusal": None, **kw})
    return SimpleNamespace(choices=[SimpleNamespace(message=msg)], usage=USAGE)


def verdict(sp, v):
    """The judge's reply: True/False a verdict, None no verdict, "refuse" a refusal."""
    if v == "refuse":
        return reply(parsed=None, refusal="I can't grade this")
    if v is None:
        return reply(parsed=None)
    return reply(parsed=sp["5.13"]["SemanticEvaluation"](is_correct=v, explanation="because"))


def drive(outputs, verdicts, task="say hi", max_retries=3, limit=30):
    """Generator, evaluator, terminator until an exit; the node updates are applied field by field."""
    sp = load()
    calls = SimpleNamespace(generator=0, judge=0, attempts=[])

    def generate(**kw):
        calls.generator += 1
        return reply(content=outputs[min(calls.generator, len(outputs)) - 1])

    def judge(**kw):
        calls.judge += 1
        return verdict(sp, verdicts[min(calls.judge, len(verdicts)) - 1])

    create = SimpleNamespace(completions=SimpleNamespace(create=generate, parse=judge))
    sp["5.12"]["client"] = SimpleNamespace(chat=create)
    sp["5.13"]["client"] = SimpleNamespace(beta=SimpleNamespace(chat=create))
    state = sp["5.11"]["ReflectionState"](trace_id="t", task_description=task, output_format=fmt(task), max_retries=max_retries)
    for _ in range(limit):
        state = sp["5.12"]["reflection_generator_node"](state)
        for k, v in sp["5.13"]["reflection_evaluator_node"](state).items():
            if k in type(state).model_fields:
                setattr(state, k, v)
        calls.attempts.append(state.attempt)
        where = sp["5.14"]["reflection_terminator_node"](state)
        if where != "generator":
            for k, v in (sp["5.14"]["dlq_node"](state) if where == "dlq" else {}).items():
                setattr(state, k, v)
            return where, state, calls
    return "never", state, calls


@pytest.mark.parametrize("budget", [1, 2, 3, 5])
def test_stage_2_failures_reach_the_dlq_after_the_budget(budget):
    where, state, calls = drive(["x"], [False], max_retries=budget)
    assert (where, state.attempt, calls.generator, calls.judge) == ("dlq", budget, budget, budget)
    assert calls.attempts == list(range(1, budget + 1)) and len(state.critiques) == budget and state.requires_human


@pytest.mark.parametrize("budget", [1, 2, 3, 5])
def test_stage_1_failures_reach_the_dlq_after_the_same_budget(budget):
    where, state, calls = drive(["not json"], [False], task="return json", max_retries=budget)
    assert (where, state.attempt, calls.generator, calls.judge) == ("dlq", budget, budget, 0)
    assert calls.attempts == list(range(1, budget + 1)) and len(state.critiques) == budget


def test_a_mix_of_both_failures_counts_each_once():
    where, state, calls = drive(["no", "{}", "no"], [False], task="return json")
    assert (where, state.attempt, calls.generator, calls.judge, calls.attempts) == ("dlq", 3, 3, 1, [1, 2, 3])


def test_a_pass_raises_nothing_and_exits():
    where, state, calls = drive(["x"], [True])
    assert (where, state.attempt, calls.generator, state.validated_result, state.critiques) == ("output", 0, 1, "x", [])


def test_a_pass_after_two_failures_counts_two():
    where, state, calls = drive(["a", "b", "c"], [False, False, True])
    assert (where, state.attempt, calls.generator, state.validated_result) == ("output", 2, 3, "c")


def test_a_stage_2_failure_keeps_its_critique_and_costs():
    _, state, _ = drive(["x"], [False], max_retries=1)
    c = state.critiques[0]
    assert (c.generated_output, c.evaluation_result, c.reflection) == ("x", "FAIL: Semantic error", "because")
    assert state.validated_result is None and state.total_tokens == 4


def graph(outputs, verdicts, task="say hi", max_retries=3):
    """The same nodes in a real LangGraph graph."""
    g = pytest.importorskip("langgraph.graph")
    sp, calls = load(), SimpleNamespace(generator=0, judge=0)

    def generate(**kw):
        calls.generator += 1
        return reply(content=outputs[min(calls.generator, len(outputs)) - 1])

    def judge(**kw):
        calls.judge += 1
        return verdict(sp, verdicts[min(calls.judge, len(verdicts)) - 1])

    chat = SimpleNamespace(completions=SimpleNamespace(create=generate, parse=judge))
    sp["5.12"]["client"] = SimpleNamespace(chat=chat)
    sp["5.13"]["client"] = SimpleNamespace(beta=SimpleNamespace(chat=chat))
    b = g.StateGraph(sp["5.11"]["ReflectionState"])
    b.add_node("generator", lambda s: sp["5.12"]["reflection_generator_node"](s))
    b.add_node("evaluator", lambda s: sp["5.13"]["reflection_evaluator_node"](s))
    b.add_node("dlq", lambda s: sp["5.14"]["dlq_node"](s))
    b.add_edge(g.START, "generator")
    b.add_edge("generator", "evaluator")
    b.add_conditional_edges("evaluator", sp["5.14"]["reflection_terminator_node"], {"output": g.END, "generator": "generator", "dlq": "dlq"})
    b.add_edge("dlq", g.END)
    out = b.compile().invoke({"trace_id": "t", "task_description": task, "output_format": fmt(task), "max_retries": max_retries}, {"recursion_limit": 25})
    return out, calls


@pytest.mark.parametrize("task,output", [("say hi", "x"), ("return json", "no")])
@pytest.mark.parametrize("failures", [1, 2])
def test_graph_goes_on_after_one_and_two_failures(task, output, failures):
    out, calls = graph([output] * failures + ["{}"], [False] * (failures if task == "say hi" else 0) + [True], task)
    assert (out["attempt"], calls.generator, out["validated_result"], len(out["critiques"])) == (failures, failures + 1, "{}", failures)
    assert not out.get("requires_human")


@pytest.mark.parametrize("task,output,judged", [("say hi", "x", 3), ("return json", "no", 0)])
def test_graph_sends_the_third_failure_to_the_dlq(task, output, judged):
    out, calls = graph([output], [False], task)
    assert (out["attempt"], calls.generator, calls.judge, out["requires_human"], len(out["critiques"])) == (3, 3, judged, True, 3)
    assert out.get("validated_result") is None


def test_graph_passes_at_once():
    out, calls = graph(["x"], [True])
    assert (out["attempt"], calls.generator, out["validated_result"], out["critiques"]) == (0, 1, "x", [])


def test_the_one_critique_class_is_the_states():
    assert "Critique" not in (CH / "lst-5.13.py").read_text().split("def reflection_evaluator_node")[0]


@pytest.mark.parametrize("task,output", [("say hi", "x"), ("return json", "no")])
def test_graph_numbers_the_failed_attempts_from_zero(task, output):
    out, _ = graph([output], [False], task)
    c = out["critiques"]
    assert [x.attempt for x in c] == [0, 1, 2]
    assert type(c[0]).model_fields["attempt"].description == "Zero-based number of the attempt that failed."


# An explicit refusal is a typed safety stop; a missing verdict is a failing grade.
def test_a_refusal_raises_judge_refused_and_counts_nothing():
    with pytest.raises(RuntimeError, match="can't grade") as e:
        drive(["x"], ["refuse"])
    assert type(e.value).__name__ == "JudgeRefused"  # drive loads its own copy of the class


def test_a_refusal_leaves_the_state_as_it_was():
    sp = load()
    sp["5.13"]["client"] = SimpleNamespace(beta=SimpleNamespace(chat=SimpleNamespace(
        completions=SimpleNamespace(parse=lambda **kw: verdict(sp, "refuse")))))
    state = sp["5.11"]["ReflectionState"](
        trace_id="t", task_description="say hi", output_format="text", validated_result="x")
    before = state.model_dump()
    with pytest.raises(sp["5.13"]["JudgeRefused"]):
        sp["5.13"]["reflection_evaluator_node"](state)
    assert state.model_dump() == before  # no commit, no counter, no critique


def test_a_missing_verdict_is_a_failing_grade_and_counts():
    _, state, calls = drive(["x"], [None], max_retries=1)
    c = state.critiques[0]
    got = (state.attempt, state.validated_result, c.evaluation_result)
    assert got == (1, None, "FAIL: No verdict")
    assert state.total_tokens == 4  # the call is still paid for


def test_a_missing_verdict_goes_back_to_the_generator_then_passes():
    where, state, calls = drive(["a", "b"], [None, True])
    assert (where, state.attempt, calls.generator, state.validated_result) == ("output", 1, 2, "b")


@pytest.mark.parametrize("budget", [1, 2, 3])
def test_missing_verdicts_exhaust_the_budget_into_the_dlq(budget):
    where, state, calls = drive(["x"], [None], max_retries=budget)
    got = (where, state.attempt, calls.judge, state.requires_human)
    assert got == ("dlq", budget, budget, True)


def test_a_false_verdict_fails_and_a_true_verdict_passes():
    failed = drive(["x"], [False], max_retries=1)[1].critiques[0]
    assert failed.evaluation_result == "FAIL: Semantic error"
    assert drive(["x"], [True])[0] == "output"


def test_a_refusal_after_a_failure_still_stops_the_run():
    with pytest.raises(RuntimeError) as e:
        drive(["a", "b"], [False, "refuse"])
    assert type(e.value).__name__ == "JudgeRefused"


def test_graph_lets_judge_refused_reach_the_caller():
    with pytest.raises(Exception) as e:
        graph(["x"], ["refuse"])
    assert type(e.value).__name__ == "JudgeRefused"


def test_graph_sends_missing_verdicts_to_the_dlq():
    out, calls = graph(["x"], [None])
    assert (out["attempt"], calls.judge, out["requires_human"]) == (3, 3, True)


# The caller states the format; JSON's check refuses NaN and Infinity.
@pytest.mark.parametrize("value", ['{"a": NaN}', '{"a": Infinity}', '{"a": -Infinity}', "not json"])
def test_stage_1_rejects_nonfinite_and_malformed_json(value):
    where, state, calls = drive([value], [True], task="return json", max_retries=1)
    assert (where, calls.judge) == ("dlq", 0)
    assert state.critiques[0].evaluation_result.startswith("FAIL: Invalid JSON")


def test_prose_that_mentions_json_goes_to_the_judge():
    sp = load()
    calls = []
    sp["5.13"]["client"] = SimpleNamespace(beta=SimpleNamespace(chat=SimpleNamespace(
        completions=SimpleNamespace(parse=lambda **kw: calls.append(1) or verdict(sp, True)))))
    st = sp["5.11"]["ReflectionState"](
        trace_id="t", task_description="Explain JSON", output_format="text", validated_result="prose")
    u = sp["5.13"]["reflection_evaluator_node"](st)
    assert u["evaluation_result"] == "PASS" and calls == [1]


def test_the_caller_must_state_the_output_format():
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        load()["5.11"]["ReflectionState"](trace_id="t", task_description="x")


@pytest.mark.parametrize("bad", [0, -1])
def test_a_budget_below_one_is_refused(bad):
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        load()["5.11"]["ReflectionState"](
            trace_id="t", task_description="x", output_format="text", max_retries=bad)


def evaluate_with(exc):
    sp = load()
    sp["5.13"]["client"] = SimpleNamespace(beta=SimpleNamespace(chat=SimpleNamespace(
        completions=SimpleNamespace(parse=lambda **kw: (_ for _ in ()).throw(exc)))))
    st = sp["5.11"]["ReflectionState"](
        trace_id="t", task_description="x", output_format="text", validated_result="x")
    return sp, sp["5.13"]["reflection_evaluator_node"](st)


def test_an_unparsable_verdict_is_a_failing_grade():
    from pydantic import ValidationError
    try:
        load()["5.13"]["SemanticEvaluation"].model_validate_json("{}")
    except ValidationError as e:
        err = e
    _, u = evaluate_with(err)
    got = (u["attempt"], u["validated_result"], u["evaluation_result"], u["total_tokens"])
    assert got == (1, None, "FAIL: No verdict", 0)


def test_a_transport_error_is_not_a_grade():
    with pytest.raises(ConnectionError):
        evaluate_with(ConnectionError("down"))
