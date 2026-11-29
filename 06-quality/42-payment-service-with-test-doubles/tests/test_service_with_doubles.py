from datetime import timedelta

import pytest

from orders.errors import GatewayDown, GatewayRejected, PaymentDeclined
from orders.models import PaidOrder


def test_a_good_card_is_charged_saved_and_confirmed(build_shop, order):
    shop = build_shop("ch_1")
    outcome = shop.service.place_order(order)
    assert (outcome.status, outcome.charge_id, outcome.attempts) == ("paid", "ch_1", 1)
    assert shop.repo.get("o-1") == PaidOrder("o-1", "ana@shop.test", order.amount, "ch_1", shop.clock.now())
    assert shop.mailer.sent == [("ana@shop.test", "Order o-1 confirmed", "We charged $19.99 (charge ch_1). Thank you!")]
    assert shop.sleeper.calls == []


def test_the_gateway_receives_the_amount_token_and_order_id(build_shop, order):
    shop = build_shop("ch_1")
    shop.service.place_order(order)
    assert shop.gateway.calls == [(order.amount, "tok_visa", "o-1")]


def test_a_declined_card_is_not_retried_or_saved(build_shop, order):
    shop = build_shop(PaymentDeclined("insufficient funds"))
    outcome = shop.service.place_order(order)
    assert (outcome.status, outcome.charge_id, outcome.attempts) == ("declined", None, 1)
    assert len(shop.repo) == 0
    assert len(shop.gateway.calls) == 1
    assert shop.mailer.sent == [("ana@shop.test", "Payment declined", "Your card was declined: insufficient funds")]


def test_a_short_outage_is_survived(build_shop, order):
    shop = build_shop(GatewayDown("a"), GatewayDown("b"), "ch_9")
    outcome = shop.service.place_order(order)
    assert (outcome.status, outcome.charge_id, outcome.attempts) == ("paid", "ch_9", 3)
    assert shop.sleeper.calls == [1, 2]
    assert shop.mailer.subjects() == ["Order o-1 confirmed"]       # one e-mail, not one per attempt


def test_a_long_outage_gives_up_without_charging(build_shop, order):
    shop = build_shop(GatewayDown("a"), GatewayDown("b"), GatewayDown("c"))
    outcome = shop.service.place_order(order)
    assert (outcome.status, outcome.charge_id, outcome.attempts) == ("unavailable", None, 3)
    assert shop.sleeper.calls == [1, 2]                            # no pointless wait after the last attempt
    assert len(shop.repo) == 0
    assert shop.mailer.subjects() == ["We could not take payment"]
    assert "not been charged" in shop.mailer.sent[0][2]


@pytest.mark.parametrize("max_attempts, waits", [(1, []), (2, [1]), (3, [1, 2]), (5, [1, 2, 4, 8])])
def test_the_number_of_attempts_can_be_chosen(build_shop, order, max_attempts, waits):
    shop = build_shop(*[GatewayDown("down")] * max_attempts, max_attempts=max_attempts)
    outcome = shop.service.place_order(order)
    assert (outcome.status, outcome.attempts) == ("unavailable", max_attempts)
    assert shop.sleeper.calls == waits


def test_the_same_order_twice_is_charged_once(build_shop, order):
    shop = build_shop("ch_1")        # a second call would run out of answers and fail loudly
    first = shop.service.place_order(order)
    second = shop.service.place_order(order)
    assert (first.status, second.status) == ("paid", "duplicate")
    assert second.charge_id == "ch_1" and second.attempts == 0
    assert len(shop.gateway.calls) == 1
    assert len(shop.mailer.sent) == 1


def test_different_orders_are_separate(build_shop, order):
    shop = build_shop("ch_1", "ch_2")
    shop.service.place_order(order)
    other = type(order)("o-2", "bo@shop.test", order.amount, "tok_2")
    assert shop.service.place_order(other).status == "paid"
    assert len(shop.repo) == 2


def test_paid_at_comes_from_the_clock(build_shop, order):
    shop = build_shop("ch_1", "ch_2")
    shop.service.place_order(order)
    shop.clock.advance(3600)
    other = type(order)("o-2", "bo@shop.test", order.amount, "tok_2")
    shop.service.place_order(other)
    assert shop.repo.get("o-2").paid_at - shop.repo.get("o-1").paid_at == timedelta(hours=1)


def test_an_unexpected_gateway_error_is_not_swallowed(build_shop, order):
    shop = build_shop(GatewayRejected("bad request"))
    with pytest.raises(GatewayRejected):
        shop.service.place_order(order)
    assert shop.mailer.sent == []
    assert len(shop.repo) == 0
