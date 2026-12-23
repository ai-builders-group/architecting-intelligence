# --8<-- [start:lst-6.18]
import asyncio  # continues lst-6.14, which has the other imports

APPROVERS = frozenset({"ops-lead", "finance-lead"})  # illustrative ids
APPROVAL_ABOVE_USD = 10_000  # compensation above this needs a human
ESCALATE_AFTER = timedelta(hours=1)  # no decision yet: page
REMIND_AFTER = timedelta(hours=4)  # still none: page again
RESEND_AFTER = timedelta(minutes=15)  # the last page failed: try sooner


def step_cost(step: SagaStep) -> Optional[float]:
    """The step's cost_usd, or None if missing or invalid. Never a silent 0."""
    cost = step.result.get("cost_usd") if isinstance(step.result, dict) else None
    if isinstance(cost, bool) or not isinstance(cost, (int, float)):
        return None
    return cost if 0 <= cost < float("inf") else None  # NaN fails both


@workflow.defn
class HighValueSaga(SagaOrchestrator):
    """Saga with mandatory human approval for compensation."""
    
    human_approved: Optional[bool] = None
    outstanding: tuple[str, ...] = ()  # rejected: left for manual resolution
    
    @workflow.run
    async def run(self, saga: SagaDefinition) -> dict[str, Any]:
        # Temporal registers a subclass only with its own @workflow.run
        return await super().run(saga)

    async def _unwind(self, error: BaseException) -> dict[str, Any]:
        report = await super()._unwind(error)
        if self.outstanding:  # nothing was undone: never report success
            report["status"] = "manual_resolution"
            report["outstanding_steps"] = list(self.outstanding)
        return report
    
    async def _compensate(self) -> tuple[list[str], list[str]]:
        """Override compensation to require human approval."""
        completed = self.saga.get_completed_steps()
        costs = [step_cost(step) for step in completed]
        
        # An unknown cost is unknown exposure: it needs approval, like a high one
        total_cost = None if None in costs else sum(costs)
        if total_cost is not None and total_cost <= APPROVAL_ABOVE_USD:
            return await super()._compensate()
        
        told = await self._notify("notify_human", {
            "saga_id": self.saga.saga_id,
            "compensation_cost": total_cost,
            "steps": [s.name for s in completed]
        })
        
        # Returning without a decision would close the workflow as Completed
        # with the charges outstanding: page until a person decides
        wait = ESCALATE_AFTER if told else RESEND_AFTER
        while self.human_approved is None:
            try:
                await workflow.wait_condition(
                    lambda: self.human_approved is not None, timeout=wait)
            except asyncio.TimeoutError:
                told = await self._notify("escalate_compensation", {
                    "saga_id": self.saga.saga_id,
                    "compensation_cost": total_cost
                })
                wait = REMIND_AFTER if told else RESEND_AFTER
        
        if not self.human_approved:
            logger.critical(
                "compensation_rejected_by_human",
                saga_id=self.saga.saga_id
            )
            # Do not compensate. Escalate for manual resolution.
            self.outstanding = tuple(s.name for s in completed)
            return [], []
        
        # Approved: compensate and report what was undone and what failed
        return await super()._compensate()
    
    async def _notify(self, activity: str, payload: dict[str, Any]) -> bool:
        """Bounded: a down channel is logged, and False makes the caller try again."""
        try:
            await workflow.execute_activity(
                activity,
                args=[payload],
                start_to_close_timeout=timedelta(seconds=10),
                schedule_to_close_timeout=timedelta(seconds=30),
            )
            return True
        except ActivityError as err:
            workflow.logger.error("%s failed: %s", activity, err)
            return False
    
    @workflow.signal
    def approve_compensation(self, operator_id: str):
        """Signal from human operator to approve compensation."""
        # operator_id is caller-supplied: authenticate in your approval service
        if operator_id not in APPROVERS:
            workflow.logger.warning(
                "approval ignored, operator_id not in APPROVERS: %s", operator_id
            )
            return
        if self.human_approved is None:
            self.human_approved = True
    
    @workflow.signal
    def reject_compensation(self, operator_id: str):
        """Signal from human operator to reject compensation."""
        # operator_id is caller-supplied: authenticate in your approval service
        if operator_id not in APPROVERS:
            workflow.logger.warning(
            "rejection ignored, operator_id not in APPROVERS: %s", operator_id)
            return
        if self.human_approved is None:
            self.human_approved = False
# --8<-- [end:lst-6.18]
