import threading

import pytest

from reports.counters import SafeCounter, UnsafeCounter


def run_in_threads(target, count):
    threads = [threading.Thread(target=target) for _ in range(count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=30)
        assert not thread.is_alive()


def test_one_thread_is_always_correct():
    counter = UnsafeCounter()
    for _ in range(1000):
        counter.increment()
    assert counter.value == 1000


@pytest.mark.parametrize("threads", [2, 3, 5])
def test_overlapping_threads_lose_updates_every_time(threads):
    """All threads read 0, wait for each other, then all write 1. The barrier makes the overlap certain."""
    barrier = threading.Barrier(threads, timeout=10)
    counter = UnsafeCounter(between=barrier.wait)
    run_in_threads(counter.increment, threads)
    assert counter.value == 1                          # `threads` increments, but only one survived


def test_the_lock_keeps_every_update():
    counter = SafeCounter()

    def many():
        for _ in range(1000):
            counter.increment()

    run_in_threads(many, 8)
    assert counter.value == 8000


def test_a_lock_cannot_be_overlapped_by_a_hook():
    """A thread holding the lock makes the others wait, so two threads can never meet at a barrier inside it."""
    lock = threading.Lock()
    barrier = threading.Barrier(2, timeout=0.3)
    outcome = []

    def inside():
        with lock:
            try:
                barrier.wait()
                outcome.append("met")
            except threading.BrokenBarrierError:
                outcome.append("alone")

    run_in_threads(inside, 2)
    assert outcome == ["alone", "alone"]
