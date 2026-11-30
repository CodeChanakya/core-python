import asyncio

import pytest

from procsys import FakeGateway, Inventory, Order, Stats, process_orders


def total_stock(inventory):
    return sum(inventory.snapshot().values())


def check_invariants(report, orders, inventory, start_stock):
    """True however the tasks interleave: one result per order, in order, and stock is neither lost nor invented."""
    assert [result.order_id for result in report.results] == [order.id for order in orders]
    shipped = sum(order.qty for order, result in zip(orders, report.results, strict=True) if result.status == "shipped")
    assert total_stock(inventory) == start_stock - shipped


def test_everything_ships_when_all_is_well(run, orders, stock, gateway):
    batch = orders(8)
    report = run(process_orders(batch, stock, gateway))
    assert report.by_status() == {"shipped": 8}
    assert stock.available("MS-2") == 2 and sorted(gateway.charged) == [order.id for order in batch]
    check_invariants(report, batch, stock, 14)


def test_results_come_back_in_the_order_given(run, orders, stock, gateway):
    batch = orders(12)
    report = run(process_orders(batch, stock, gateway, workers=4))
    assert [result.order_id for result in report.results] == [order.id for order in batch]


@pytest.mark.parametrize("workers, queue_size", [(1, 1), (1, 10), (3, 1), (3, 4), (8, 2), (50, 1)])
def test_any_shape_gives_the_same_totals(run, orders, workers, queue_size):
    inventory, gateway = Inventory({"MS-2": 7}), FakeGateway()
    batch = orders(25)
    report = run(process_orders(batch, inventory, gateway, workers=workers, queue_size=queue_size))
    assert report.by_status() == {"out_of_stock": 18, "shipped": 7}
    assert inventory.available("MS-2") == 0 and len(gateway.charged) == 7
    check_invariants(report, batch, inventory, 7)


def test_never_more_charges_at_once_than_workers(run, orders):
    gateway = FakeGateway()
    run(process_orders(orders(40), Inventory({"MS-2": 100}), gateway, workers=4, queue_size=2))
    assert 1 < gateway.max_in_flight <= 4


def test_one_worker_means_one_at_a_time(run, orders):
    gateway = FakeGateway()
    run(process_orders(orders(10), Inventory({"MS-2": 100}), gateway, workers=1))
    assert gateway.max_in_flight == 1


def test_a_big_batch_through_a_tiny_queue_finishes(run, orders):
    report = run(process_orders(orders(300), Inventory({"MS-2": 300}), FakeGateway(), workers=3, queue_size=1))
    assert report.by_status() == {"shipped": 300}


def test_no_orders(run, stock, gateway):
    assert run(process_orders([], stock, gateway)).results == ()


def test_temporary_failures_are_retried_and_waited_for(run, orders, stock, waits):
    gateway = FakeGateway(temporary_failures={"A01": 2})
    report = run(process_orders(orders(2), stock, gateway, workers=1, sleep=waits))
    assert [(result.status, result.attempts) for result in report.results] == [("shipped", 3), ("shipped", 1)]
    assert waits.recorded == [0.1, 0.2] and gateway.calls["A01"] == 3


def test_a_gateway_that_never_recovers_gives_up_and_returns_the_stock(run, orders, stock, waits):
    gateway = FakeGateway(temporary_failures={"A01": 99})
    batch = orders(2)
    report = run(process_orders(batch, stock, gateway, workers=1, sleep=waits, attempts=4))
    first = report.results[0]
    assert (first.status, first.attempts, gateway.calls["A01"]) == ("failed", 4, 4)
    assert waits.recorded == [0.1, 0.2, 0.4]
    assert stock.available("MS-2") == 9
    check_invariants(report, batch, stock, 14)


def test_a_declined_card_is_tried_once_and_returns_the_stock(run, orders, stock, waits):
    gateway = FakeGateway(declined={"A02"})
    batch = orders(3)
    report = run(process_orders(batch, stock, gateway, sleep=waits))
    assert report.ids("declined") == ["A02"] and gateway.calls["A02"] == 1 and waits.recorded == []
    assert "A02" not in gateway.charged
    assert stock.available("MS-2") == 8
    check_invariants(report, batch, stock, 14)


def test_a_repeated_order_id_is_processed_once(run, orders, stock, gateway):
    batch = orders(3) + orders(2)
    report = run(process_orders(batch, stock, gateway, workers=1))
    assert report.by_status() == {"duplicate": 2, "shipped": 3}
    assert gateway.calls["A01"] == 1 and stock.available("MS-2") == 7


@pytest.mark.parametrize("qty", [0, -1, 1.5, "2", None, True])
def test_invalid_quantities_are_results_not_crashes(run, stock, gateway, qty):
    report = run(process_orders([Order("X1", "MS-2", qty), Order("X2", "MS-2", 1)], stock, gateway))
    assert report.results[0].status == "invalid" and report.results[1].status == "shipped"
    assert stock.available("MS-2") == 9


def test_an_unknown_product_is_out_of_stock(run, stock, gateway):
    report = run(process_orders([Order("X1", "NOPE", 1)], stock, gateway))
    assert report.results[0].status == "out_of_stock"


def test_a_bug_in_one_order_does_not_stop_the_others(run, orders, stock):
    class Exploding(FakeGateway):
        async def charge(self, order):
            if order.id == "A02":
                raise RuntimeError("bug in the gateway")
            await super().charge(order)

    batch = orders(4)
    report = run(process_orders(batch, stock, Exploding(), workers=2))
    assert report.by_status() == {"error": 1, "shipped": 3}
    assert "RuntimeError: bug in the gateway" in report.results[1].detail
    check_invariants(report, batch, stock, 14)


def test_cancelling_a_run_gives_every_reservation_back(run, orders):
    inventory = Inventory({"MS-2": 10})
    gateway = FakeGateway(hold=asyncio.Event())              # the gateway never answers

    async def attempt():
        try:
            async with asyncio.timeout(0.2):
                await process_orders(orders(6), inventory, gateway, workers=3)
        except TimeoutError:
            pass
        return len(asyncio.all_tasks())

    assert run(attempt()) == 1                               # only the test runner's own task is left
    assert inventory.available("MS-2") == 10 and gateway.in_flight == 0


@pytest.mark.parametrize("workers, queue_size", [(0, 1), (1, 0), (-1, 5)])
def test_bad_sizes(run, stock, gateway, workers, queue_size):
    with pytest.raises(ValueError):
        run(process_orders([], stock, gateway, workers=workers, queue_size=queue_size))


def test_invoices_are_written_in_threads_and_counted(run, orders, stock, gateway):
    stats = Stats()
    report = run(process_orders(orders(9), stock, gateway, workers=3, stats=stats))
    assert stats.get("invoices") == 9
    assert report.results[0].invoice == "INV-A01 anonymous MS-2 x1"
