"""lst-6.15 booking key and lst-6.1 blob path, offline.

Fields are hashed as a tuple, so 'a:b'+'c' and 'a'+'b:c' differ; the cancel derives its
key from the forward key. The leg id is in the key. Each path part is encoded.
"""
import asyncio
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

pytest.importorskip("temporalio")
pytest.importorskip("httpx")
CH = Path(__file__).resolve().parents[2] / "chapters/ch06"


def run(name, **env):
    ns = {"__name__": f"m{name}", **env}
    exec(compile((CH / f"lst-{name}.py").read_text(), name, "exec"), ns)
    return ns


ARGS = dict(tenant_id="t1", order_id="o1", leg_id="out", version=1, origin="A",
            destination="B", date="2026-12-16")


def test_fields_cannot_run_together():
    key = run("6.15")["forward_key"]
    assert key(ARGS | {"tenant_id": "a:b", "order_id": "c"}) != key(
        ARGS | {"tenant_id": "a", "order_id": "b:c"})


def test_two_legs_of_one_order_keep_separate_keys():
    key = run("6.15")["forward_key"]
    assert key(ARGS) != key(ARGS | {"leg_id": "return"})


def test_the_key_is_stable_across_retries():
    key = run("6.15")["forward_key"]
    assert key(ARGS) == key(dict(ARGS))


def test_the_cancel_finds_the_booking_by_the_forward_key():
    ns = run("6.15")
    sent = []

    class Client:
        async def __aenter__(self):
            return self

        async def __aexit__(self, *a):
            return False

        async def post(self, url, json, timeout):
            sent.append((url.rsplit("/", 1)[-1], json))
            body = {"confirmation": "C", "price": 1.0, "airline": "X", "status": "refunded"}
            return NS(status_code=200, raise_for_status=lambda: None, json=lambda: body)

    ns["httpx"] = NS(AsyncClient=Client)
    asyncio.run(ns["book_flight"](ARGS))
    asyncio.run(ns["cancel_flight"](ARGS))
    (_, booked), (_, cancelled) = sent
    assert cancelled["booking_key"] == booked["idempotency_key"] == ns["forward_key"](ARGS)
    assert cancelled["idempotency_key"] != booked["idempotency_key"]


def test_a_slash_in_an_id_cannot_add_a_path_level():
    key = run("6.1")["blob_key"]
    assert key("t/1", "w", "c") != key("t", "1/w", "c")
    assert key("t/1", "w", "c").count("/") == 2


@pytest.mark.parametrize("bad", ["", ".", ".."])
def test_unsafe_components_are_refused(bad):
    with pytest.raises(ValueError):
        run("6.1")["blob_key"]("t", bad, "c")


def test_store_event_uses_the_encoded_key():
    seen = []
    ns = run("6.1", upload_to_blob_storage=lambda k, d: seen.append(k) or f"s3://b/{k}",
             generate_event_id=lambda: "e")
    ns["store_event"]("t/1", "w", {"x": "y" * 20_000})
    assert seen and seen[0].startswith("t%2F1/w/")
