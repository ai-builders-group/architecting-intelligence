# --8<-- [start:lst-5.13]
# src/04_probabilistic_state_machine/nodes/reflection_evaluator.py
from __future__ import annotations
import json
from typing import get_args
from openai import OpenAI
from openai import LengthFinishReasonError
from pydantic import BaseModel, Field, ValidationError

client = OpenAI()

class JudgeRefused(RuntimeError):
    """The judge refused to grade: a safety stop.

    No retry and no commit; the caller handles it.
    """

def reject_nonfinite(constant: str) -> float:
    """json.loads accepts NaN and Infinity, which JSON does not; refuse them."""
    raise ValueError(f"{constant} is not valid JSON")

class SemanticEvaluation(BaseModel):
    """
    Structured output from the semantic validator.
    """
    is_correct: bool = Field(description="Does the output correctly solve the task?")
    explanation: str = Field(description="Reasoning for the verdict.")

def reflection_evaluator_node(state: ReflectionState) -> dict:
    """
    Two-stage validator: Deterministic + Stochastic.
    
    Stage 1: Syntactic checks (fast, cheap).
    Stage 2: Semantic checks (slow, expensive).
    
    Returns:
        State update dict with evaluation result and critique appended.

    Raises:
        JudgeRefused: the judge refused to grade. The run ends there.
    """
    
    # The state's own critique class (Listing 5.11); a copy would not validate
    Critique = get_args(type(state).model_fields["critiques"].annotation)[0]
    
    generated_output = state.validated_result
    evaluation_result = "PASS"
    reflection = ""
    
    # --- Stage 1: Deterministic Checks ---
    # Example: If the caller asked for JSON, validate it
    if state.output_format == "json":
        try:
            json.loads(generated_output, parse_constant=reject_nonfinite)
        except ValueError as e:  # JSONDecodeError is a ValueError, as is NaN
            evaluation_result = f"FAIL: Invalid JSON - {e}"
            reflection = "The output is not valid JSON. Ensure proper formatting."
            # Return the critique as an update and exit early
            return {
                "validated_result": None,
                "evaluation_result": evaluation_result,
                "reflection": reflection,
                "attempt": state.attempt + 1,
                "critiques": state.critiques + [Critique(
                    attempt=state.attempt,
                    generated_output=generated_output,
                    evaluation_result=evaluation_result,
                    reflection=reflection
                )]
            }
    
    # --- Stage 2: Semantic Validation (LLM-as-Judge) ---
    prompt = f"""Evaluate the following output for correctness.

Task Description:
{state.task_description}

Generated Output:
{generated_output}

Respond ONLY with valid JSON:
{{
  "is_correct": boolean,
  "explanation": "string"
}}
"""
    
    try:
        response = client.beta.chat.completions.parse(
            model="gpt-6-luna",  # Tier 1 validator
            messages=[{"role": "user", "content": prompt}],
            response_format=SemanticEvaluation,
            reasoning_effort="none",  # temperature needs this
            temperature=0
        )
    except (ValidationError, LengthFinishReasonError):  # no usable verdict
        response = None
    
    message = response.choices[0].message if response else None
    if message is not None and message.refusal:  # a safety stop, not a grade
        raise JudgeRefused(message.refusal)
    eval_result = message.parsed if message is not None else None
    
    # Update token/cost tracking (a failed parse leaves no usage to add)
    usage = response.usage if response else None
    total_tokens = state.total_tokens + (usage.total_tokens if usage else 0)
    total_cost_usd = state.total_cost_usd + (
        usage.prompt_tokens * 0.10 / 1_000_000 +
        usage.completion_tokens * 0.50 / 1_000_000
        if usage else 0.0
    )
    
    if eval_result is None:  # no verdict: a failing grade, never a pass
        evaluation_result = "FAIL: No verdict"
        reflection = "The judge returned no verdict; this attempt failed."
    elif not eval_result.is_correct:
        evaluation_result = "FAIL: Semantic error"
        reflection = eval_result.explanation

    if evaluation_result != "PASS":
        # Return the critique as an update
        return {
            "validated_result": None,
            "evaluation_result": evaluation_result,
            "reflection": reflection,
            "attempt": state.attempt + 1,
            "critiques": state.critiques + [Critique(
                attempt=state.attempt,
                generated_output=generated_output,
                evaluation_result=evaluation_result,
                reflection=reflection
            )],
            "total_tokens": total_tokens,
            "total_cost_usd": total_cost_usd
        }
    
    # Success! Keep the validated result
    return {
        "evaluation_result": evaluation_result,
        "reflection": reflection,
        "total_tokens": total_tokens,
        "total_cost_usd": total_cost_usd
    }
# --8<-- [end:lst-5.13]
