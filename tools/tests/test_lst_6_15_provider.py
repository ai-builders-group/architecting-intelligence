"""Idempotent booking, offline: lst-6.15 keeps no local cache. A fake provider stores the arguments with
the result under the idempotency key: the same arguments get the stored booking back; changed
arguments under the same key are the provider's mismatch error, which book_flight raises."""
import asyncio
import sys
import types
from pathlib import Path

import pytest

httpx = pytest.importorskip("httpx")
if "temporalio" not in sys.modules:
    try:
        import temporalio  # noqa: F401
    except ImportError:  # offline: activity.defn only registers the function
        activity = types.SimpleNamespace(defn=lambda f: f)
        sys.modules["temporalio"] = types.SimpleNamespace(activity=activity)
CH = Path(__file__).resolve().parents[2] / "chapters/ch06"
ARGS = dict(tenant_id="t1", order_id="o1", leg_id="out", version=1, origin="A",
            destination="B", date="2026-12-16")


class Provider:
    def __init__(self):
        self.store, self.bookings = {}, 0

    def client(self):
        provider = self

        class Client:
            async def __aenter__(self):
                return self

            async def __aexit__(self, *a):
                return False

            async def post(self, url, json, timeout):
                key = json["idempotency_key"]
                sent = {k: v for k, v in json.items() if k != "idempotency_key"}
                request = httpx.Request("POST", url)
                if key in provider.store:
                    stored_args, result = provider.store[key]
                    if stored_args != sent:
                        return httpx.Response(
                            409, json={"error": "idempotency_key_mismatch"}, request=request)
                    return httpx.Response(200, json=result, request=request)
                provider.bookings += 1
                result = {"confirmation": f"C{provider.bookings}", "price": 100.0, "airline": "X"}
                provider.store[key] = (sent, result)
                return httpx.Response(201, json=result, request=request)

        return Client


@pytest.fixture
def run():
    provider = Provider()
    ns = {"__name__": "m615p"}
    exec(compile((CH / "lst-6.15.py").read_text(), "6.15", "exec"), ns)
    ns["httpx"] = type("H", (), {"AsyncClient": provider.client()})
    return provider, lambda args: asyncio.run(ns["book_flight"](args))


def test_a_retry_with_the_same_arguments_gets_the_stored_booking(run):
    provider, book = run
    first, again = book(ARGS), book(dict(ARGS))
    assert first == again and first.confirmation_code == "C1" and provider.bookings == 1


@pytest.mark.parametrize("change", [{"date": "2026-12-17"}, {"destination": "C"}, {"origin": "Z"}])
def test_changed_arguments_under_the_same_key_are_a_mismatch_error(run, change):
    provider, book = run
    book(ARGS)
    with pytest.raises(httpx.HTTPStatusError) as err:
        book(ARGS | change)
    assert err.value.response.status_code == 409 and provider.bookings == 1


def test_the_wrapper_keeps_no_local_cache():
    text = (CH / "lst-6.15.py").read_text()
    assert "cache" not in text.replace("No local cache.", "").lower()
