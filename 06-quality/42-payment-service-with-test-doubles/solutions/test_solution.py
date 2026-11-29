from datetime import UTC, datetime
from unittest.mock import Mock

import pytest

from solution import ExpiringCache, RecordingMailer, retry


def test_the_recording_mailer():
    mailer = RecordingMailer()
    mailer.send("a@x.test", "One", "1")
    mailer.send("b@x.test", "Two", "2")
    mailer.send("a@x.test", "Three", "3")
    assert mailer.subjects() == ["One", "Two", "Three"]
    assert [mail[1] for mail in mailer.sent_to("a@x.test")] == ["One", "Three"]
    assert mailer.sent_to("nobody@x.test") == []
    assert mailer.last() == ("a@x.test", "Three", "3")


def test_last_of_nothing():
    with pytest.raises(LookupError):
        RecordingMailer().last()


def test_retry_returns_the_first_success_without_waiting():
    sleep = Mock()
    assert retry(lambda: "ok", sleep=sleep) == "ok"
    sleep.assert_not_called()


def test_retry_waits_longer_each_time():
    operation = Mock(side_effect=[ConnectionError(), ConnectionError(), "ok"])
    sleep = Mock()
    assert retry(operation, attempts=3, sleep=sleep) == "ok"
    assert [c.args[0] for c in sleep.call_args_list] == [1, 2]


def test_retry_gives_up_and_raises_the_last_error():
    operation = Mock(side_effect=[ConnectionError("1"), ConnectionError("2"), ConnectionError("3")])
    sleep = Mock()
    with pytest.raises(ConnectionError, match="3"):
        retry(operation, attempts=3, sleep=sleep)
    assert operation.call_count == 3
    assert sleep.call_count == 2


def test_retry_only_retries_the_errors_it_is_told_to():
    operation = Mock(side_effect=ValueError("a bug"))
    with pytest.raises(ValueError):
        retry(operation, retry_on=(ConnectionError,), sleep=Mock())
    assert operation.call_count == 1


def test_retry_needs_at_least_one_attempt():
    with pytest.raises(ValueError):
        retry(lambda: 1, attempts=0)


class Clock:
    def __init__(self):
        self.value = datetime(2026, 6, 15, 12, 0, tzinfo=UTC)

    def now(self):
        return self.value


def test_the_cache_expires_by_the_clock_not_by_waiting():
    clock = Clock()
    cache = ExpiringCache(clock, ttl=60)
    cache.set("token", "abc")
    assert cache.get("token") == "abc"
    clock.value = clock.value.replace(second=59)
    assert cache.get("token") == "abc"
    clock.value = clock.value.replace(minute=1, second=0)
    assert cache.get("token") is None
    assert cache.get("token", "gone") == "gone"


def test_setting_again_restarts_the_timer():
    clock = Clock()
    cache = ExpiringCache(clock, ttl=60)
    cache.set("k", 1)
    clock.value = clock.value.replace(second=45)
    cache.set("k", 2)
    clock.value = clock.value.replace(minute=1, second=30)
    assert cache.get("k") == 2
