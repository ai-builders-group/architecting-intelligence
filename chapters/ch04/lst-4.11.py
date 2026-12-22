# --8<-- [start:lst-4.11]
# Continues lst-4.9: put IntentClass, Entity and RoutingDecision, with their
# imports, above this file.
import asyncio
import logging
import time
from enum import Enum
from pydantic import BaseModel

class FallbackStrategy(str, Enum):
    SAFE_AGENT = "safe_agent"  # Route to general-purpose support agent
    HUMAN_QUEUE = "human_queue"  # Immediate escalation
    CACHED_RESPONSE = "cached_response"  # Return pre-written message

class RouterConfig(BaseModel):
    """Configuration for router reliability."""
    timeout_seconds: float = 2.0
    max_retries: int = 2
    fallback_strategy: FallbackStrategy = FallbackStrategy.SAFE_AGENT
    circuit_breaker_threshold: float = 0.10  # Open circuit if error rate > 10%
    circuit_breaker_cooldown_seconds: float = 60.0

class CircuitBreakerState(str, Enum):
    CLOSED = "closed"  # Normal operation
    OPEN = "open"      # Too many failures, bypass router
    HALF_OPEN = "half_open"  # Testing recovery

def alert_oncall(message: str) -> None:
    """Stub: page your on-call engineer here. It must not raise."""
    logging.getLogger(__name__).error(message)

class RobustRouter:
    """
    Production router with circuit breaker pattern.
    """
    # Yours to supply, in a subclass: async def _route_internal(self, query), which
    # returns your router's RoutingDecision. HybridRouter.route of lst-4.10 blocks:
    # run it with asyncio.to_thread, or the timeout below can't fire.
    _route_internal = None

    def __init__(self, config: RouterConfig):
        self.config = config
        self.circuit_state = CircuitBreakerState.CLOSED
        self.error_count = 0
        self.request_count = 0
    
    async def route(self, query: str) -> RoutingDecision:
        """
        Route with automatic fallback on failure.
        """
        if self._route_internal is None:  # no router: a fallback would hide that
            raise NotImplementedError("Supply _route_internal, the call to your router")
        self.request_count += 1
        
        # Check circuit breaker
        if self.circuit_state != CircuitBreakerState.CLOSED:
            now = time.monotonic()
            if now - self.opened_at < self.config.circuit_breaker_cooldown_seconds:
                return self._execute_fallback(query, reason="Circuit breaker open")
            # Let one request per cool-down test the router, whatever became of the last
            self.circuit_state = CircuitBreakerState.HALF_OPEN
            self.opened_at = now
        
        try:
            # Attempt routing with timeout
            decision = await asyncio.wait_for(
                self._route_internal(query),
                timeout=self.config.timeout_seconds
            )
            
            if self.circuit_state == CircuitBreakerState.HALF_OPEN:
                self.circuit_state = CircuitBreakerState.CLOSED
                self.error_count = self.request_count = 0
            
            # Check confidence threshold. An ADVERSARIAL result keeps its refusal
            # route at any confidence, as in lst-4.10
            if (decision.confidence < 0.85
                    and decision.intent != IntentClass.ADVERSARIAL):
                return self._execute_fallback(query, reason="Low confidence")
            
            return decision
            
        except asyncio.TimeoutError:
            self.error_count += 1
            self._check_circuit_breaker()
            return self._execute_fallback(query, reason="Timeout")
        
        except Exception as e:
            self.error_count += 1
            self._check_circuit_breaker()
            return self._execute_fallback(query, reason=f"Exception: {str(e)}")
    
    def _check_circuit_breaker(self):
        """Open circuit if error rate exceeds threshold."""
        if self.request_count < 100:
            return  # Not enough data
        
        error_rate = self.error_count / self.request_count
        
        if error_rate > self.config.circuit_breaker_threshold:
            self.circuit_state = CircuitBreakerState.OPEN
            self.opened_at = time.monotonic()
            # Trigger alert to on-call engineer
            alert_oncall(f"Router circuit breaker OPEN. Error rate: {error_rate:.2%}")
    
    def _execute_fallback(self, query: str, reason: str) -> RoutingDecision:
        """
        Execute fallback strategy when routing fails.
        """
        if self.config.fallback_strategy == FallbackStrategy.SAFE_AGENT:
            return RoutingDecision(
                reasoning=f"Router fallback triggered: {reason}. Routing to general support agent.",
                intent=IntentClass.SUPPORT,
                confidence=0.5,  # Mark as low-confidence for monitoring
                entities=[]
            )
        elif self.config.fallback_strategy == FallbackStrategy.HUMAN_QUEUE:
            return RoutingDecision(
                reasoning=f"Router failure: {reason}. Escalating to human.",
                intent=IntentClass.SUPPORT,
                confidence=0.0,
                entities=[{"key": "escalation_reason", "value": reason}]
            )
        else:
            raise NotImplementedError(f"Fallback strategy {self.config.fallback_strategy} not implemented")
# --8<-- [end:lst-4.11]
