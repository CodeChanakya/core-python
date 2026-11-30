"""Workers take jobs from a queue. A stop signal (one per worker) tells them to finish."""
import queue
import threading
from dataclasses import dataclass

STOP = object()


@dataclass(frozen=True)
class Outcome:
    ok: bool
    value: object | None
    error: str | None


def run_pipeline(items, work, *, workers=3, maxsize=0):
    """Run work(item) for every item on `workers` threads. Returns one Outcome per item, in input order.

    `maxsize` limits how many jobs may wait in the queue: when it is full, the producer (this thread)
    has to wait. That is called backpressure, and it stops a fast producer from using all the memory.
    """
    if workers < 1:
        raise ValueError("workers must be at least 1")
    jobs = queue.Queue(maxsize=maxsize)
    outcomes = {}
    lock = threading.Lock()

    def worker():
        while True:
            job = jobs.get()
            try:
                if job is STOP:
                    return
                index, item = job
                try:
                    outcome = Outcome(True, work(item), None)
                except Exception as error:
                    outcome = Outcome(False, None, f"{type(error).__name__}: {error}")
                with lock:
                    outcomes[index] = outcome
            finally:
                jobs.task_done()

    threads = [threading.Thread(target=worker, name=f"pipeline-{n}") for n in range(workers)]
    for thread in threads:
        thread.start()
    count = 0
    for index, item in enumerate(items):
        jobs.put((index, item))
        count += 1
    for _ in threads:
        jobs.put(STOP)
    for thread in threads:
        thread.join()
    return [outcomes[index] for index in range(count)]
