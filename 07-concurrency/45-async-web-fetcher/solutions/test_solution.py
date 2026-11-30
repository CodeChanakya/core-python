import asyncio

import pytest

from solution import map_limited, run_all, with_retries


def test_run_all_keeps_the_order_even_when_the_last_finishes_first():
    async def go():
        first_may_finish = asyncio.Event()

        async def first():
            await first_may_finish.wait()
            return "first"

        async def second():
            first_may_finish.set()
            return "second"

        return await run_all(first(), second())

    assert asyncio.run(go()) == ["first", "second"]


def test_run_all_with_nothing():
    assert asyncio.run(run_all()) == []


def test_run_all_raises_an_exception_group():
    async def bad():
        raise ValueError("boom")

    async def go():
        with pytest.raises(ExceptionGroup) as caught:
            await run_all(bad(), asyncio.sleep(0, "fine"))
        return caught.value.exceptions

    (error,) = asyncio.run(go())
    assert isinstance(error, ValueError)


class Flaky:
    def __init__(self, failures):
        self.failures = failures
        self.calls = 0

    async def __call__(self):
        self.calls += 1
        if self.calls <= self.failures:
            raise ConnectionError(f"try {self.calls}")
        return "ok"


async def fake_sleep_recorder():
    waited = []

    async def sleep(seconds):
        waited.append(seconds)

    return waited, sleep


def test_retries_wait_longer_each_time_without_really_waiting():
    async def go():
        waited, sleep = await fake_sleep_recorder()
        flaky = Flaky(2)
        return await with_retries(flaky, attempts=3, sleep=sleep), flaky.calls, waited

    assert asyncio.run(go()) == ("ok", 3, [1, 2])


def test_retries_give_up_and_raise_the_last_error():
    async def go():
        waited, sleep = await fake_sleep_recorder()
        with pytest.raises(ConnectionError, match="try 3"):
            await with_retries(Flaky(99), attempts=3, sleep=sleep)
        return waited

    assert asyncio.run(go()) == [1, 2]


def test_retries_only_for_the_errors_named():
    async def go():
        async def bug():
            raise KeyError("a bug")

        with pytest.raises(KeyError):
            await with_retries(bug, retry_on=(ConnectionError,), sleep=asyncio.sleep)

    asyncio.run(go())


def test_retries_need_an_attempt():
    with pytest.raises(ValueError):
        asyncio.run(with_retries(Flaky(0), attempts=0))


def test_map_limited_reaches_the_limit_but_never_passes_it():
    async def go():
        running = most = 0
        meet = asyncio.Event()

        async def work(item):
            nonlocal running, most
            running += 1
            most = max(most, running)
            if running >= 3:
                meet.set()
            await meet.wait()                          # the first three wait for each other
            running -= 1
            return item * 10

        return await map_limited(work, range(7), limit=3), most

    results, most = asyncio.run(go())
    assert results == [0, 10, 20, 30, 40, 50, 60]
    assert most == 3


def test_map_limited_needs_a_positive_limit():
    with pytest.raises(ValueError):
        asyncio.run(map_limited(asyncio.sleep, [1], 0))
