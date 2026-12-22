# chapters/ch02/lst-2.13.py
# Continues lst-2.12: RefundDecision, NeedsManager and Decimal come from there.
from decimal import Decimal

# lst-2.14, shown later in the chapter: the one place the threshold is set.
# lst-2.10's exit_criteria and the floor below both read this mapping.
EXIT_CRITERIA = {
    'confidence_threshold': 0.85,
    'max_retries': 2,
    'timeout_seconds': 15.0}


def get_order_details(order_id: str) -> dict:
    """Bind this lookup to the authenticated customer and ticket (not shown)."""
    raise NotImplementedError


def calculate_refund_amount(order: dict) -> Decimal:
    """The full amount due under the refund policy (not shown)."""
    raise NotImplementedError


# --8<-- [start:lst-2.13]
# lst-2.13 (continues lst-2.12)
import json
import sqlite3
from contextlib import closing
from pydantic import ValidationError
READ_ACTIONS = {
    sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION}
CONFIDENCE_FLOOR = Decimal(str(EXIT_CRITERIA['confidence_threshold']))  # lst-2.14
def sql_guardrail(sql: str) -> bool:
    seen = set()
    def authorize(action, *_):  # (1)
        seen.add(action)
        return (sqlite3.SQLITE_OK if action in READ_ACTIONS
                else sqlite3.SQLITE_DENY)
    with closing(  # (2)
        sqlite3.connect("file:schema_only.db?mode=ro", uri=True)) as con:
        con.set_authorizer(authorize)
        try:
            ops = [row[1] for row in con.execute("EXPLAIN " + sql)]  # (3)
        except (sqlite3.Error, sqlite3.Warning):
            return False  # (4)
    return sqlite3.SQLITE_SELECT in seen and "Vacuum" not in ops  # (5)

def as_number(value):
    try:
        number = Decimal(str(value))
    except ArithmeticError:
        return None
    return number if number.is_finite() else None

def refund_guardrail(raw_json: str) -> bool:
    try:
        data = json.loads(raw_json)  # (6)
    except ValueError:  # JSONDecodeError is a ValueError, as is a 4,301-digit int
        return False
    if not isinstance(data, dict):
        return False
    approve = data.get("outcome") == "approve"
    confidence = as_number(data.get("confidence"))
    amount = as_number(data.get("refund_amount"))
    if data.get("outcome") == "escalate":
        raise NeedsManager("requested review")
    if confidence is not None and confidence < CONFIDENCE_FLOOR:
        raise NeedsManager("low confidence")
    if approve and amount is not None and amount > REFUND_AUTO_LIMIT:
        raise NeedsManager("above REFUND_AUTO_LIMIT")
    if approve and amount is not None and isinstance(data.get("order_id"), str):
        order = get_order_details(data["order_id"])
        if amount != calculate_refund_amount(order):
            raise NeedsManager("amount mismatch")
    try:
        RefundDecision.model_validate_json(raw_json)
    except ValidationError:
        return False
    return True
REFUND_GUARDRAILS = [refund_guardrail]  # (7)
# --8<-- [end:lst-2.13]


def dispatch_refund(generate, escalate):
    feedback = None
    for attempt in range(3):
        try:
            raw = generate(feedback)
            if refund_guardrail(raw):
                return raw
            feedback = "invalid response format"
        except NeedsManager:
            break
    return escalate()


def handle_refund(order: dict, generate, escalate):
    """Companion only: the amount-due check runs before the model is asked.
    An order whose amount due is over the limit goes straight to a person."""
    if calculate_refund_amount(order) > REFUND_AUTO_LIMIT:
        return escalate()  # over the limit: the model is never asked
    return dispatch_refund(generate, escalate)
