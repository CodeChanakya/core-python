"""Worked answers to exercises 2, 3 and 5. They stand alone."""
import asyncio
import threading


def retry_delays(base, attempts):
    """Exercise 2: the waits between attempts, doubling each time. 4 attempts means 3 waits."""
    return [base * 2**step for step in range(max(attempts - 1, 0))]


async def gather_limited(factories, limit):
    """Exercise 3: run the coroutines made by `factories` (functions with no arguments), at most `limit` at once.
    The results come back in the order of the factories."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    gate = asyncio.Semaphore(limit)

    async def run_one(factory):
        async with gate:
            return await factory()

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(run_one(factory)) for factory in factories]
    return [task.result() for task in tasks]


class SafeCounter:
    """Exercise 5: a counter that any number of threads can add to without losing an update."""

    def __init__(self):
        self._value = 0
        self._lock = threading.Lock()

    def increment(self, amount=1):
        with self._lock:
            self._value += amount

    @property
    def value(self):
        with self._lock:
            return self._value
