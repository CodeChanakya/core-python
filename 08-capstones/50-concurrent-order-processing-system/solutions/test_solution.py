import asyncio
import threading

import pytest

from solution import SafeCounter, gather_limited, retry_delays


@pytest.mark.parametrize("base, attempts, expected", [(0.1, 4, [0.1, 0.2, 0.4]), (1, 1, []), (1, 0, []), (3, 3, [3, 6])])
def test_retry_delays(base, attempts, expected):
    assert retry_delays(base, attempts) == expected


def test_gather_limited_keeps_order_and_the_limit():
    state = {"now": 0, "most": 0}

    def make(value):
        async def job():
            state["now"] += 1
            state["most"] = max(state["most"], state["now"])
            await asyncio.sleep(0)
            await asyncio.sleep(0)
            state["now"] -= 1
            return value * 10
        return job

    assert asyncio.run(gather_limited([make(n) for n in range(9)], 3)) == [n * 10 for n in range(9)]
    assert state["most"] == 3


def test_gather_limited_of_nothing_and_a_bad_limit():
    assert asyncio.run(gather_limited([], 2)) == []
    with pytest.raises(ValueError):
        asyncio.run(gather_limited([], 0))


def test_safe_counter_with_many_threads():
    counter = SafeCounter()
    barrier = threading.Barrier(6)

    def work():
        barrier.wait()
        for _ in range(1_000):
            counter.increment()

    threads = [threading.Thread(target=work) for _ in range(6)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=60)
    assert counter.value == 6_000
