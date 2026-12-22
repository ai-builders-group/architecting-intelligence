# --8<-- [start:lst-6.14]
# architecting-intelligence/src/06_durable/saga_orchestrator.py
from temporalio import workflow, activity
from temporalio.common import RetryPolicy
from temporalio.exceptions import ActivityError, ApplicationError
from pydantic import BaseModel, Field
from typing import Callable, Any, Optional
from datetime import timedelta
from enum import Enum

with workflow.unsafe.imports_passed_through():
    import structlog

logger = structlog.get_logger()

class SagaStepStatus(str, Enum):
    """Status of a Saga step."""
    PENDING = "pending"
    IN_FLIGHT = "in_flight"
    COMPLETED = "completed"
    COMPENSATED = "compensated"
    FAILED = "failed"
    NEEDS_RECONCILIATION = "needs_reconciliation"

class SagaStep(BaseModel):
    """Definition of a single step in a Saga."""
    name: str = Field(description="Human-readable step identifier")
    forward_activity: str = Field(description="Activity name for forward transaction")
    compensate_activity: str = Field(description="Activity name for compensation")
    forward_args: dict[str, Any] = Field(default_factory=dict)
    compensate_args: dict[str, Any] = Field(default_factory=dict)
    timeout: timedelta = Field(default=timedelta(seconds=30))
    status: SagaStepStatus = Field(default=SagaStepStatus.PENDING)
    result: Optional[Any] = Field(default=None, description="Forward transaction result")
    resolve_activity: Optional[str] = Field(
        default=None,
        description="Final step only: looks the forward effect up by business key "
                    "and returns 'committed', 'absent' or 'unknown'",
    )

class SagaDefinition(BaseModel):
    """Complete Saga specification."""
    saga_id: str
    steps: list[SagaStep]
    
    def get_completed_steps(self) -> list[SagaStep]:
        """Return steps that need compensation if Saga fails."""
        return [s for s in self.steps if s.status in (
            SagaStepStatus.COMPLETED, SagaStepStatus.IN_FLIGHT)]

# Raised by an activity only when the provider confirmed the call took no effect
NO_EFFECT = "NoEffect"

def is_definite_failure(error: BaseException) -> bool:
    """True only with explicit no-effect evidence. A timeout, exhausted retries
    or a non-retryable error can all arrive after the provider committed."""
    cause = getattr(error, "cause", None)
    return isinstance(cause, ApplicationError) and cause.type == NO_EFFECT

@workflow.defn
class SagaOrchestrator:
    """
    Orchestration-based Saga implementation.
    
    Executes forward transactions sequentially. On failure, compensates
    completed steps and a non-final step in flight, in reverse order.
    The final step has no compensation: if its outcome is unknown, the
    Saga unwinds nothing and escalates it for reconciliation.
    Every cancel_* must look the booking up by business key, treat a
    missing booking as cancelled, and refuse a forward call that lands later.
    """
    
    def __init__(self) -> None:
        self.saga: Optional[SagaDefinition] = None
    
    @workflow.run
    async def run(self, saga: SagaDefinition) -> dict[str, Any]:
        """Execute the Saga with automatic compensation on failure."""
        self.saga = saga
        
        logger.info(
            "saga_started",
            saga_id=saga.saga_id,
            num_steps=len(saga.steps)
        )
        
        try:
            # Forward path: execute each transaction
            for i, step in enumerate(saga.steps):
                logger.info(
                    "saga_step_started",
                    saga_id=saga.saga_id,
                    step_name=step.name,
                    step_index=i
                )
                
                # Compensate this step too if it fails midway
                step.status = SagaStepStatus.IN_FLIGHT
                try:
                    # Execute forward transaction as a Temporal Activity
                    result = await workflow.execute_activity(
                        step.forward_activity,
                        args=[step.forward_args],
                        start_to_close_timeout=step.timeout,
                        retry_policy=RetryPolicy(
                            maximum_attempts=3,
                            initial_interval=timedelta(seconds=1),
                        )
                    )
                except ActivityError as forward_error:
                    if i < len(saga.steps) - 1:
                        raise  # non-final: stays IN_FLIGHT, so C_k runs
                    # Final step: no C_n exists, so never unwind blindly
                    step.status = SagaStepStatus.NEEDS_RECONCILIATION
                    outcome = await self._resolve_final(step, forward_error)
                    if outcome == "failed":
                        step.status = SagaStepStatus.FAILED
                        return await self._unwind(forward_error)
                    if outcome != "committed":
                        escalated = await self._escalate(step, str(forward_error))
                        return {
                            "status": "needs_reconciliation",
                            "error": str(forward_error),
                            "unresolved_step": step.name,
                            "escalated": escalated,
                            "compensated_steps": [],
                        }
                    result = None  # committed: only the reply was lost
                
                # Mark step as completed (persisted in workflow state)
                step.status = SagaStepStatus.COMPLETED
                step.result = result
                
                logger.info(
                    "saga_step_completed",
                    saga_id=saga.saga_id,
                    step_name=step.name,
                    result=result
                )
            
            # All steps succeeded
            return {
                "status": "success",
                "results": [s.result for s in saga.steps]
            }
            
        except Exception as e:
            # Failure detected: initiate compensation
            return await self._unwind(e)

    async def _unwind(self, error: BaseException) -> dict[str, Any]:
        """Compensate in reverse order and report exactly what was undone."""
        logger.error(
            "saga_failed",
            saga_id=self.saga.saga_id,
            error=str(error),
            completed_steps=len(self.saga.get_completed_steps())
        )

        compensated, failed = await self._compensate()

        return {
            "status": "compensation_failed" if failed else "compensated",
            "error": str(error),
            "compensated_steps": compensated,
            "failed_compensations": failed,
        }

    async def _resolve_final(self, step: SagaStep, error: ActivityError) -> str:
        """Classify the final step: 'committed', 'failed' or 'unknown'. Never raises."""
        if is_definite_failure(error):
            return "failed"
        if step.resolve_activity is None:
            return "unknown"
        try:
            found = await workflow.execute_activity(
                step.resolve_activity,
                args=[step.forward_args],
                start_to_close_timeout=step.timeout,
                # All attempts; without it a failing lookup retries forever
                schedule_to_close_timeout=3 * step.timeout,
            )
        except Exception:
            return "unknown"
        # 'absent' must also fence the key, so a late forward call is refused
        if found == "committed":
            return "committed"
        return "failed" if found == "absent" else "unknown"
            
    async def _escalate(self, step: SagaStep, error: str) -> bool:
        """Hand a step to a human; a down pager is logged, never raised."""
        try:
            await workflow.execute_activity(
                "escalate_to_human",
                args=[{
                    "saga_id": self.saga.saga_id,
                    "failed_step": step.name,
                    "error": error,
                    "context": step.compensate_args
                }],
                start_to_close_timeout=timedelta(seconds=10),
                schedule_to_close_timeout=timedelta(seconds=30),
            )
            return True
        except Exception as esc_error:
            workflow.logger.error("escalation failed: %s", esc_error)
            return False
            
    async def _compensate(self) -> tuple[list[str], list[str]]:
        """Execute compensation logic in reverse order."""
        completed = self.saga.get_completed_steps()
        compensated: list[str] = []
        failed: list[str] = []
        
        # Reverse order: compensate most recent step first
        for step in reversed(completed):
            logger.info(
                "saga_compensating",
                saga_id=self.saga.saga_id,
                step_name=step.name
            )
            
            try:
                await workflow.execute_activity(
                    step.compensate_activity,
                    args=[step.compensate_args],
                    start_to_close_timeout=step.timeout,
                    retry_policy=RetryPolicy(
                        maximum_attempts=5,  # Aggressive retry for compensation
                        initial_interval=timedelta(seconds=2),
                        backoff_coefficient=2.0,
                    )
                )
                
                step.status = SagaStepStatus.COMPENSATED
                compensated.append(step.name)
                
                logger.info(
                    "saga_step_compensated",
                    saga_id=self.saga.saga_id,
                    step_name=step.name
                )
                
            except ActivityError as comp_error:
                # Compensation failed: mark as failed and continue
                # (Do not halt compensation of other steps)
                step.status = SagaStepStatus.FAILED
                failed.append(step.name)
                
                logger.critical(
                    "saga_compensation_failed",
                    saga_id=self.saga.saga_id,
                    step_name=step.name,
                    error=str(comp_error)
                )
                
                # Escalate to human for manual intervention
                try:
                    await workflow.execute_activity(
                        "escalate_to_human",
                        args=[{
                            "saga_id": self.saga.saga_id,
                            "failed_step": step.name,
                            "error": str(comp_error),
                            "context": step.compensate_args
                        }],
                        start_to_close_timeout=timedelta(seconds=10),
                        schedule_to_close_timeout=timedelta(seconds=30),
                    )
                except ActivityError as esc_error:
                    workflow.logger.error("escalation failed: %s", esc_error)
                continue

        return compensated, failed


# --8<-- [end:lst-6.14]
