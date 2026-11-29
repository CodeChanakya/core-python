from datetime import UTC, datetime
from decimal import Decimal
from unittest.mock import ANY, Mock, call, create_autospec

import pytest

from orders.doubles import FixedClock
from orders.errors import GatewayDown, PaymentDeclined
from orders.models import Order
from orders.ports import Gateway, Mailer, Repo
from orders.service import OrderService

NOON = datetime(2026, 6, 15, 12, 0, tzinfo=UTC)
ORDER = Order("o-1", "ana@shop.test", Decimal("19.99"), "tok_1")


@pytest.fixture
def parts():
    """Mocks that only allow the methods the real thing has, called the way the real thing is called."""
    gateway = create_autospec(Gateway, instance=True)
    mailer = create_autospec(Mailer, instance=True)
    repo = create_autospec(Repo, instance=True)
    repo.get.return_value = None
    sleep = Mock()
    service = OrderService(gateway, mailer, repo, FixedClock(NOON), sleep=sleep)
    return service, gateway, mailer, repo, sleep


def test_the_gateway_is_charged_once_with_the_right_arguments(parts):
    service, gateway, *_ = parts
    gateway.charge.return_value = "ch_1"
    service.place_order(ORDER)
    gateway.charge.assert_called_once_with(Decimal("19.99"), "tok_1", "o-1")


def test_a_declined_card_sends_one_mail_and_saves_nothing(parts):
    service, gateway, mailer, repo, sleep = parts
    gateway.charge.side_effect = PaymentDeclined("no funds")
    service.place_order(ORDER)
    mailer.send.assert_called_once_with("ana@shop.test", "Payment declined", "Your card was declined: no funds")
    repo.save.assert_not_called()
    sleep.assert_not_called()


def test_side_effect_can_be_a_list_of_answers(parts):
    service, gateway, mailer, repo, sleep = parts
    gateway.charge.side_effect = [GatewayDown("x"), GatewayDown("y"), "ch_5"]
    assert service.place_order(ORDER).charge_id == "ch_5"
    assert gateway.charge.call_count == 3
    assert sleep.call_args_list == [call(1), call(2)]


def test_a_known_duplicate_never_reaches_the_gateway(parts):
    service, gateway, mailer, repo, sleep = parts
    repo.get.return_value = Mock(charge_id="ch_old")
    outcome = service.place_order(ORDER)
    assert (outcome.status, outcome.charge_id) == ("duplicate", "ch_old")
    gateway.charge.assert_not_called()
    mailer.send.assert_not_called()


def test_the_steps_happen_in_the_right_order():
    """One parent mock records every call on its children, in order."""
    manager = Mock()
    manager.repo.get.return_value = None
    manager.gateway.charge.return_value = "ch_1"
    service = OrderService(manager.gateway, manager.mailer, manager.repo, FixedClock(NOON), sleep=manager.sleep)
    service.place_order(ORDER)
    assert manager.mock_calls == [
        call.repo.get("o-1"),
        call.gateway.charge(Decimal("19.99"), "tok_1", "o-1"),
        call.repo.save(ANY),
        call.mailer.send("ana@shop.test", "Order o-1 confirmed", ANY),
    ]


def test_autospec_refuses_a_misspelt_method(parts):
    _, gateway, *_ = parts
    with pytest.raises(AttributeError):
        gateway.charge_card(Decimal("1.00"), "tok", "o-9")


def test_autospec_refuses_the_wrong_arguments(parts):
    _, gateway, *_ = parts
    with pytest.raises(TypeError):
        gateway.charge(Decimal("1.00"))


def test_a_plain_mock_accepts_anything_which_is_why_autospec_exists():
    gateway = Mock()
    gateway.charge_card("any", "thing", "at all")            # no error, yet no real gateway has this method
    gateway.charge_card.assert_called_once()


def test_wraps_calls_the_real_object_and_records_it():
    real = Mock(return_value=42)
    spy = Mock(wraps=real)
    assert spy(1, 2) == 42
    real.assert_called_once_with(1, 2)
    spy.assert_called_once_with(1, 2)
