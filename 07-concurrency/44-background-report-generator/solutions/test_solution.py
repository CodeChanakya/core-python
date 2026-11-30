import threading

import pytest

from solution import Tally, parallel_map, run_limited


def test_parallel_map_keeps_the_order():
    assert parallel_map(lambda n: n * 2, [3, 1, 2], workers=3) == [6, 2, 4]
    assert parallel_map(str, [], workers=2) == []


def test_parallel_map_keeps_the_order_even_when_the_last_finishes_first():
    first_done = threading.Event()

    def work(n):
        if n == 0:
            assert first_done.wait(timeout=10)        # item 0 waits until item 1 has finished
            return "zero"
        first_done.set()
        return "one"

    assert parallel_map(work, [0, 1], workers=2) == ["zero", "one"]


def test_parallel_map_raises_the_error_on_the_calling_thread():
    with pytest.raises(ZeroDivisionError):
        parallel_map(lambda n: 10 // n, [5, 0, 2], workers=2)


def test_parallel_map_needs_a_worker():
    with pytest.raises(ValueError):
        parallel_map(str, [1], workers=0)


def test_tally_loses_nothing():
    tally = Tally()

    def many():
        for _ in range(500):
            tally.add("a")
            tally.add("b", 2)

    threads = [threading.Thread(target=many) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert tally.snapshot() == {"a": 4000, "b": 8000}


def test_tally_snapshot_is_a_copy():
    tally = Tally()
    tally.add("x")
    copy = tally.snapshot()
    copy["x"] = 99
    assert tally.snapshot() == {"x": 1}


def test_run_limited_never_exceeds_the_limit_and_does_reach_it():
    """Exactly `limit` tasks meet at the barrier, so the most that ever ran at once is exactly `limit`."""
    barrier = threading.Barrier(3, timeout=10)

    def task_for(n):
        def task():
            barrier.wait()
            return n
        return task

    results, most = run_limited([task_for(n) for n in range(6)], limit=3)
    assert results == list(range(6))
    assert most == 3


def test_run_limited_with_a_limit_of_one():
    results, most = run_limited([lambda: "a", lambda: "b", lambda: "c"], limit=1)
    assert (results, most) == (["a", "b", "c"], 1)


def test_run_limited_needs_a_positive_limit():
    with pytest.raises(ValueError):
        run_limited([], 0)
