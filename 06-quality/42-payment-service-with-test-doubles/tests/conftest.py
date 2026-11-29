from datetime import UTC, datetime
from decimal import Decimal
from types import SimpleNamespace

import pytest

from orders.doubles import FakeRepo, FixedClock, SleepRecorder, SpyMailer, StubGateway
from orders.models import Order
from orders.service import OrderService

NOON = datetime(2026, 6, 15, 12, 0, tzinfo=UTC)


@pytest.fixture
def order():
    return Order("o-1", "ana@shop.test", Decimal("19.99"), "tok_visa")


@pytest.fixture
def build_shop():
    """A fixture that returns a FUNCTION, so each test can choose what the gateway answers."""
    def build(*outcomes, max_attempts=3):
        gateway, mailer, repo = StubGateway(*outcomes), SpyMailer(), FakeRepo()
        clock, sleeper = FixedClock(NOON), SleepRecorder()
        service = OrderService(gateway, mailer, repo, clock, sleep=sleeper, max_attempts=max_attempts)
        return SimpleNamespace(service=service, gateway=gateway, mailer=mailer, repo=repo, clock=clock, sleeper=sleeper)
    return build
