import threading

import pytest

from reports.ticker import Ticker


def test_it_ticks_until_stopped():
    reached = threading.Event()
    calls = []

    def tick():
        calls.append(1)
        if len(calls) >= 3:
            reached.set()

    ticker = Ticker(0, tick).start()
    assert reached.wait(timeout=10)
    ticker.stop()
    count = len(calls)
    assert count >= 3 and ticker.ticks >= 3 - 1
    assert len(calls) == count                         # nothing happens after stop()
    assert not ticker._thread.is_alive()


def test_stop_wakes_a_long_sleep_at_once():
    started = threading.Event()
    ticker = Ticker(3600, started.set).start()         # would sleep for an hour between ticks
    assert started.wait(timeout=10)
    ticker.stop(timeout=5)                             # returns promptly because Event.wait() is interrupted
    assert not ticker._thread.is_alive()


def test_stop_twice_and_stop_before_start_are_fine():
    ticker = Ticker(1, lambda: None)
    ticker.stop()
    ticker.stop()
    started = Ticker(1, lambda: None).start()
    started.stop()
    started.stop()


def test_the_context_manager_starts_and_stops():
    reached = threading.Event()
    with Ticker(0, reached.set) as ticker:
        assert reached.wait(timeout=10)
    assert not ticker._thread.is_alive()


def test_an_error_in_the_function_is_kept_and_stops_the_loop():
    def fail():
        raise RuntimeError("boom")

    ticker = Ticker(0, fail).start()
    ticker._thread.join(timeout=10)
    assert isinstance(ticker.error, RuntimeError) and str(ticker.error) == "boom"
    assert ticker.ticks == 0
    assert not ticker._thread.is_alive()


def test_a_negative_interval():
    with pytest.raises(ValueError, match="negative"):
        Ticker(-1, lambda: None)
