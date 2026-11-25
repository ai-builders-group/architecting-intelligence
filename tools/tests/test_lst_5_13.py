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
    sys.modules["openai"] = types.SimpleNamespace(OpenAI=lambda: None)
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


USAGE = SimpleNamespace(total_tokens=2, prompt_tokens=1, completion_tokens=1)


def reply(**kw): return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(**kw))], usage=USAGE)


def drive(outputs, verdicts, task="say hi", max_retries=3, limit=30):
    """Generator, evaluator, terminator until an exit; the node updates are applied field by field."""
    sp = load()
    calls = SimpleNamespace(generator=0, judge=0, attempts=[])

    def generate(**kw):
        calls.generator += 1
        return reply(content=outputs[min(calls.generator, len(outputs)) - 1])

    def judge(**kw):
        calls.judge += 1
        ok = verdicts[min(calls.judge, len(verdicts)) - 1]
        return reply(parsed=sp["5.13"]["SemanticEvaluation"](is_correct=ok, explanation="because"))

    create = SimpleNamespace(completions=SimpleNamespace(create=generate, parse=judge))
    sp["5.12"]["client"] = SimpleNamespace(chat=create)
    sp["5.13"]["client"] = SimpleNamespace(beta=SimpleNamespace(chat=create))
    state = sp["5.11"]["ReflectionState"](trace_id="t", task_description=task, max_retries=max_retries)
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
        ok = verdicts[min(calls.judge, len(verdicts)) - 1]
        return reply(parsed=sp["5.13"]["SemanticEvaluation"](is_correct=ok, explanation="because"))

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
    out = b.compile().invoke({"trace_id": "t", "task_description": task, "max_retries": max_retries}, {"recursion_limit": 25})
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
