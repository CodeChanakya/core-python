"""Worked answers to exercises 2, 3 and 5."""
import threading
from concurrent.futures import ThreadPoolExecutor


def parallel_map(func, items, workers=4):
    """Exercise 2: like map(), but on threads. Results are in the order of `items`.
    If a call raises, the first error (in input order) is raised here, on the calling thread."""
    if workers < 1:
        raise ValueError("workers must be at least 1")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(func, items))          # map() yields results in input order, and re-raises errors


class Tally:
    """Exercise 3: count things from many threads without losing a count."""

    def __init__(self):
        self._counts = {}
        self._lock = threading.Lock()

    def add(self, key, amount=1):
        with self._lock:
            self._counts[key] = self._counts.get(key, 0) + amount

    def snapshot(self):
        """A copy, so the caller cannot change the tally (or see it change half way through a loop)."""
        with self._lock:
            return dict(self._counts)


def run_limited(tasks, limit):
    """Exercise 5: run callables on threads, never more than `limit` at the same moment.
    Returns (results in input order, the most that ever ran at once)."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    gate = threading.Semaphore(limit)
    lock = threading.Lock()
    running = 0
    most = 0
    results = [None] * len(tasks)

    def guarded(index, task):
        nonlocal running, most
        with gate:                                   # blocks while `limit` tasks are already inside
            with lock:
                running += 1
                most = max(most, running)
            try:
                results[index] = task()
            finally:
                with lock:
                    running -= 1

    threads = [threading.Thread(target=guarded, args=(i, t)) for i, t in enumerate(tasks)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return results, most
