import asyncio

import pytest

from procsys import Inventory


def test_reserve_and_release(run):
    inventory = Inventory({"A": 5})
    assert run(inventory.reserve("A", 3)) is True
    assert inventory.available("A") == 2
    inventory.release("A", 3)
    assert inventory.available("A") == 5


@pytest.mark.parametrize("sku, qty, ok", [("A", 5, True), ("A", 6, False), ("B", 1, False)])
def test_reserve_only_when_enough(run, sku, qty, ok):
    inventory = Inventory({"A": 5})
    assert run(inventory.reserve(sku, qty)) is ok
    assert inventory.available("A") == (0 if ok and sku == "A" else 5)


async def race(inventory, tasks):
    return await asyncio.gather(*(inventory.reserve("A", 1) for _ in range(tasks)))


@pytest.mark.parametrize("tasks", [2, 5, 20])
def test_with_the_lock_never_more_than_the_stock_is_sold(run, tasks):
    inventory = Inventory({"A": 1}, safe=True)
    answers = run(race(inventory, tasks))
    assert answers.count(True) == 1 and inventory.available("A") == 0


def test_without_the_lock_the_last_item_is_sold_twice(run):
    """This is the bug the lock exists to prevent. An await between the read and the write lets another task in."""
    inventory = Inventory({"A": 1}, safe=False)
    answers = run(race(inventory, 2))
    assert answers == [True, True]


def test_a_release_that_lands_in_the_middle_of_a_reserve_is_not_lost(run):
    """The reserve has read 5 and is waiting. A release adds 2. The reserve then writes: 5 + 2 - 1 must be 6, not 4."""
    async def scenario():
        inventory = Inventory({"A": 5})
        task = asyncio.create_task(inventory.reserve("A", 1))
        await asyncio.sleep(0)                           # let the task start: it has now read the stock and is waiting
        inventory.release("A", 2)
        await task
        return inventory.available("A")

    assert run(scenario()) == 6


def test_snapshot_is_a_copy():
    inventory = Inventory({"A": 1})
    inventory.snapshot()["A"] = 99
    assert inventory.available("A") == 1
