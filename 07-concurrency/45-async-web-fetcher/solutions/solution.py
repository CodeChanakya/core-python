"""Worked answers to exercises 2, 3 and 5."""
import asyncio


async def run_all(*coroutines):
    """Exercise 2: run coroutines at the same time and return their results in the order given.
    If one raises, the others are cancelled and the error is raised (inside an ExceptionGroup)."""
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(coroutine) for coroutine in coroutines]
    return [task.result() for task in tasks]


async def with_retries(make_attempt, *, attempts=3, sleep=asyncio.sleep, retry_on=(Exception,)):
    """Exercise 3: call `make_attempt()` (which returns a new coroutine each time) until it succeeds.
    Waits 1, 2, 4 ... seconds between tries, never after the last. `sleep` is handed in so a test need not wait."""
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    for attempt in range(1, attempts + 1):
        try:
            return await make_attempt()
        except retry_on:
            if attempt == attempts:
                raise
            await sleep(2 ** (attempt - 1))


async def map_limited(function, items, limit):
    """Exercise 5: await function(item) for every item, never more than `limit` at the same moment.
    Results are in input order."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    gate = asyncio.Semaphore(limit)

    async def one(item):
        async with gate:
            return await function(item)

    return await run_all(*(one(item) for item in items))
