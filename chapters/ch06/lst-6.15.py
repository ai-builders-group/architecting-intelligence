# --8<-- [start:lst-6.15]
# architecting-intelligence/src/06_durable/saga_activities.py
from temporalio import activity
from pydantic import BaseModel
import httpx
import hashlib
import json

class FlightBooking(BaseModel):
    """Result of flight booking activity."""
    confirmation_code: str
    cost_usd: float
    airline: str

def forward_key(args: dict) -> str:
    """The forward call's business key, the same on every retry and cancel.

    The fields are hashed as a JSON tuple, not joined with ':', so no two
    field lists collide. leg_id keeps two flights in one order apart.
    """
    fields = [args["tenant_id"], args["order_id"], args["leg_id"], "book",
              args["version"]]
    return hashlib.sha256(
        json.dumps(fields, separators=(",", ":")).encode()
    ).hexdigest()[:16]

@activity.defn
async def book_flight(args: dict) -> FlightBooking:
    """
    Forward transaction: Book a flight.
    
    Idempotent: the key holds business IDs only (tenant, order, leg, version).
    The provider stores the arguments with the result and returns that result
    for a reused key only if the arguments match; changed arguments are its
    mismatch error, which raise_for_status() raises here. No local cache.
    """
    # Generate idempotency key
    idempotency_key = forward_key(args)
    
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://airline-api.example.com/bookings",
            json={
                "origin": args["origin"],
                "destination": args["destination"],
                "date": args["date"],
                "idempotency_key": idempotency_key
            },
            timeout=30.0
        )
        response.raise_for_status()
        data = response.json()
    
    return FlightBooking(
        confirmation_code=data["confirmation"],
        cost_usd=data["price"],
        airline=data["airline"]
    )

@activity.defn
async def cancel_flight(args: dict) -> dict:
    """
    Compensation transaction: Cancel a flight booking.
    
    Finds the booking by the forward call's business key (tenant, order,
    leg, version), because a step in flight may have no confirmation code yet.
    Idempotent: a missing booking counts as already cancelled.
    """
    # The same key book_flight sent, so the provider can find the booking
    booking_key = forward_key(args)
    
    idempotency_key = hashlib.sha256(
        f"{booking_key}:cancel".encode()
    ).hexdigest()[:16]
    
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://airline-api.example.com/cancellations",
            json={
                "booking_key": booking_key,
                "idempotency_key": idempotency_key
            },
            timeout=30.0
        )
        if response.status_code == 404:
            # Nothing booked under this key: already cancelled. The provider
            # keeps the key blocked, so a booking that lands later is refused.
            return {"refund_amount": 0.0, "status": "not_found"}
        response.raise_for_status()
        data = response.json()
    
    return {
        "refund_amount": data.get("refund", 0.0),
        "status": data["status"]  # "refunded", "travel_credit", "non_refundable"
    }

# Similar pairs for hotel and car rental...
# --8<-- [end:lst-6.15]
