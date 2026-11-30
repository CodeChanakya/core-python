import asyncio

import pytest

from procsys import FakeGateway, Inventory, Order


def run(coroutine, limit=30):
    """Run one coroutine to the end. A test that hangs fails after `limit` seconds instead of for ever."""
    async def guarded():
        async with asyncio.timeout(limit):
            return await coroutine

    return asyncio.run(guarded())


@pytest.fixture(name="run")
def run_fixture():
    return run


@pytest.fixture
def waits():
    """A fake sleep that records the delays it was asked for."""
    recorded = []

    async def fake_sleep(delay):
        recorded.append(delay)

    fake_sleep.recorded = recorded
    return fake_sleep


def make_orders(count, sku="MS-2", qty=1, prefix="A"):
    return [Order(f"{prefix}{number:02d}", sku, qty) for number in range(1, count + 1)]


@pytest.fixture
def orders():
    return make_orders


@pytest.fixture
def stock():
    return Inventory({"MS-2": 10, "KB-1": 4})


@pytest.fixture
def gateway():
    return FakeGateway()
