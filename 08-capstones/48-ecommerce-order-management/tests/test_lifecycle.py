import itertools

import pytest

from shop import (ALLOWED, EmptyOrder, InsufficientStock, InvalidQuantity, InvalidTransition, OrderNotFound,
                  PaymentMismatch, Status, UnknownProduct)

DRIVERS = {
    Status.NEW: lambda service, order: None,
    Status.PAID: lambda service, order: service.pay(order.id, order.quote.total_cents),
    Status.SHIPPED: lambda service, order: (service.pay(order.id, order.quote.total_cents), service.ship(order.id)),
    Status.DELIVERED: lambda service, order: (service.pay(order.id, order.quote.total_cents), service.ship(order.id),
                                              service.deliver(order.id)),
    Status.CANCELLED: lambda service, order: service.cancel(order.id),
}
MOVES = {
    Status.PAID: lambda service, order: service.pay(order.id, order.quote.total_cents),
    Status.SHIPPED: lambda service, order: service.ship(order.id),
    Status.DELIVERED: lambda service, order: service.deliver(order.id),
    Status.CANCELLED: lambda service, order: service.cancel(order.id),
}


def new_order(service, customer):
    return service.place_order(customer, [("MS-2", 1)])


@pytest.mark.parametrize("start, target", [(a, b) for a, b in itertools.product(Status, repeat=2) if b is not Status.NEW], ids=lambda status: status.value)
def test_every_pair_of_statuses(service, ravi, start, target):
    """20 combinations (nothing ever moves back to new): the move works exactly when the table says it may, else nothing changes."""
    order = new_order(service, ravi)
    DRIVERS[start](service, order)
    assert order.status is start
    before = list(order.history)
    if target in ALLOWED[start]:
        MOVES[target](service, order)
        assert order.status is target
        assert order.history == [*before, target]
    else:
        with pytest.raises(InvalidTransition) as caught:
            MOVES[target](service, order)
        assert (caught.value.old, caught.value.new) == (start, target)
        assert order.status is start and order.history == before


def test_the_happy_path(service, ravi):
    order = new_order(service, ravi)
    service.pay(order.id, order.quote.total_cents)
    service.ship(order.id)
    service.deliver(order.id)
    assert order.history == [Status.NEW, Status.PAID, Status.SHIPPED, Status.DELIVERED]


def test_order_numbers_count_up(service, ravi):
    assert [new_order(service, ravi).id for _ in range(3)] == ["ORD-0001", "ORD-0002", "ORD-0003"]


@pytest.mark.parametrize("paid", [0, 1, 2_499, 2_501, 10_000])
def test_paying_the_wrong_amount(service, ravi, paid):
    order = new_order(service, ravi)                 # a mouse is 20.00 plus 5.00 shipping
    assert order.quote.total_cents == 2_500
    with pytest.raises(PaymentMismatch) as caught:
        service.pay(order.id, paid)
    assert (caught.value.expected, caught.value.paid) == (2_500, paid)
    assert order.status is Status.NEW


def test_paying_twice_is_an_invalid_move_not_a_payment_error(service, ravi):
    order = new_order(service, ravi)
    service.pay(order.id, order.quote.total_cents)
    with pytest.raises(InvalidTransition):
        service.pay(order.id, 1)


def test_placing_an_order_reserves_the_stock(service, catalog, ravi):
    service.place_order(ravi, [("MS-2", 2), ("CB-3", 7)])
    assert (catalog.available("MS-2"), catalog.available("CB-3")) == (3, 93)


def test_repeated_skus_are_merged(service, ravi):
    order = service.place_order(ravi, [("MS-2", 1), ("CB-3", 2), ("MS-2", 2)])
    assert [(line.sku, line.qty) for line in order.lines] == [("MS-2", 3), ("CB-3", 2)]


def test_an_oversell_reserves_nothing_and_creates_no_order(service, catalog, ravi):
    with pytest.raises(InsufficientStock):
        service.place_order(ravi, [("KB-1", 2), ("MS-2", 6)])
    assert (catalog.available("KB-1"), catalog.available("MS-2")) == (10, 5)
    assert service.orders_for("Ravi") == []
    assert new_order(service, ravi).id == "ORD-0001"           # the failed attempt did not use up a number


def test_the_last_item_cannot_be_sold_twice(service, ravi, asha):
    service.place_order(ravi, [("MS-2", 5)])
    with pytest.raises(InsufficientStock):
        service.place_order(asha, [("MS-2", 1)])


@pytest.mark.parametrize("items, error", [([], EmptyOrder), ([("NOPE", 1)], UnknownProduct), ([("MS-2", 0)], InvalidQuantity),
                                          ([("MS-2", -2)], InvalidQuantity), ([("MS-2", 1.5)], InvalidQuantity)])
def test_bad_orders(service, catalog, ravi, items, error):
    with pytest.raises(error):
        service.place_order(ravi, items)
    assert catalog.available("MS-2") == 5


def test_the_price_is_copied_into_the_order(service, catalog, ravi):
    order = new_order(service, ravi)
    catalog.set_price("MS-2", 9_999)
    assert order.lines[0].unit_cents == 2_000
    service.pay(order.id, 2_500)                              # still the old price: the payment is accepted
    assert new_order(service, ravi).lines[0].unit_cents == 9_999


def test_cancelling_a_new_order_returns_the_stock_and_refunds_nothing(service, catalog, ravi):
    order = service.place_order(ravi, [("MS-2", 2)])
    assert service.cancel(order.id) == 0
    assert catalog.available("MS-2") == 5


def test_cancelling_a_paid_order_refunds_it(service, catalog, ravi):
    order = service.place_order(ravi, [("MS-2", 2)])
    service.pay(order.id, order.quote.total_cents)
    assert service.cancel(order.id) == order.quote.total_cents == 4_500
    assert catalog.available("MS-2") == 5


def test_a_cancelled_order_cannot_return_stock_twice(service, catalog, ravi):
    order = service.place_order(ravi, [("MS-2", 2)])
    service.cancel(order.id)
    with pytest.raises(InvalidTransition):
        service.cancel(order.id)
    assert catalog.available("MS-2") == 5


def test_a_shipped_order_cannot_be_cancelled(service, catalog, ravi):
    order = service.place_order(ravi, [("MS-2", 2)])
    service.pay(order.id, order.quote.total_cents)
    service.ship(order.id)
    with pytest.raises(InvalidTransition):
        service.cancel(order.id)
    assert catalog.available("MS-2") == 3


def test_an_unknown_order(service):
    for action in (service.get, service.ship, service.deliver, service.cancel):
        with pytest.raises(OrderNotFound, match="ORD-0099"):
            action("ORD-0099")
    with pytest.raises(OrderNotFound):
        service.pay("ORD-0099", 1)


def test_revenue_counts_only_money_kept(service, ravi, asha):
    first, second, third, fourth = (service.place_order(ravi, [("MS-2", 1)]) for _ in range(4))
    service.pay(first.id, 2_500)
    service.pay(second.id, 2_500)
    service.ship(second.id)
    service.pay(third.id, 2_500)
    service.cancel(third.id)
    assert service.revenue_cents() == 5_000                    # first (paid) and second (shipped); third refunded, fourth unpaid
    assert fourth.status is Status.NEW


def test_finding_orders(service, ravi, asha):
    mine = service.place_order(asha, [("CB-3", 1)])
    service.place_order(ravi, [("CB-3", 1)])
    assert service.orders_for("Asha") == [mine]
    assert service.in_status(Status.NEW) != [] and service.in_status(Status.PAID) == []
