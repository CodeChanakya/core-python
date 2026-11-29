"""The stand-ins need tests too. A stand-in with a bug makes every test that uses it lie."""
from datetime import UTC, datetime
from decimal import Decimal

import pytest

from orders.doubles import FakeRepo, FixedClock, SleepRecorder, SpyMailer, StubGateway
from orders.errors import GatewayDown
from orders.models import PaidOrder

START = datetime(2026, 6, 15, 12, 0, tzinfo=UTC)


def test_the_clock_stands_still_until_moved():
    clock = FixedClock(START)
    assert clock.now() == clock.now() == START
    clock.advance(90)
    assert clock.now() == datetime(2026, 6, 15, 12, 1, 30, tzinfo=UTC)


def test_the_stub_answers_in_order_and_notes_the_calls():
    stub = StubGateway("ch_1", GatewayDown("x"), "ch_3")
    assert stub.charge(Decimal("1"), "t", "o-1") == "ch_1"
    with pytest.raises(GatewayDown):
        stub.charge(Decimal("2"), "t", "o-2")
    assert stub.charge(Decimal("3"), "t", "o-3") == "ch_3"
    assert [call[2] for call in stub.calls] == ["o-1", "o-2", "o-3"]


def test_the_stub_fails_loudly_when_asked_too_often():
    stub = StubGateway("ch_1")
    stub.charge(Decimal("1"), "t", "o")
    with pytest.raises(AssertionError, match="more times"):
        stub.charge(Decimal("1"), "t", "o")


def test_the_spy_remembers():
    spy = SpyMailer()
    spy.send("a@b.test", "One", "x")
    spy.send("c@d.test", "Two", "y")
    assert spy.subjects() == ["One", "Two"]
    assert spy.sent[1] == ("c@d.test", "Two", "y")


def test_the_fake_repo_behaves_like_a_repository():
    repo = FakeRepo()
    assert repo.get("o-1") is None
    paid = PaidOrder("o-1", "a@b.test", Decimal("1.00"), "ch_1", START)
    repo.save(paid)
    assert repo.get("o-1") is paid
    assert len(repo) == 1
    repo.save(PaidOrder("o-1", "a@b.test", Decimal("1.00"), "ch_2", START))
    assert len(repo) == 1 and repo.get("o-1").charge_id == "ch_2"


def test_the_sleep_recorder_does_not_sleep():
    recorder = SleepRecorder()
    recorder(30)
    recorder(60)
    assert recorder.calls == [30, 60]
