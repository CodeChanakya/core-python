"""Worked answers to exercises 2, 3 and 5.

The functions that run in a child process are at the top level of this module, so the child can find them.
"""
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from itertools import islice


def chunked(items, size):
    """Exercise 2: lists of at most `size` items, in order. chunked(range(5), 2) -> [0,1], [2,3], [4]."""
    if size < 1:
        raise ValueError("size must be at least 1")
    iterator = iter(items)
    while chunk := list(islice(iterator, size)):
        yield chunk


def sum_of_squares(numbers):
    return sum(n * n for n in numbers)


def parallel_sum_of_squares(numbers, processes=2, chunk_size=100):
    """Exercise 3: split into chunks, square-and-add each chunk in a process, add the partial sums."""
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=processes, mp_context=context) as pool:
        return sum(pool.map(sum_of_squares, chunked(numbers, chunk_size)))


def add_evens(shared, numbers):
    """Runs in a child: counts the even numbers it is given into a counter all the children share."""
    found = sum(1 for n in numbers if n % 2 == 0)
    with shared.get_lock():
        shared.value += found


def count_evens_shared(numbers, processes=3):
    """Exercise 5: each process counts the evens in its share, and adds them to ONE shared counter."""
    context = multiprocessing.get_context("spawn")
    shared = context.Value("i", 0)
    numbers = list(numbers)
    size = max(1, -(-len(numbers) // processes))                # round up, so no number is left out
    workers = [context.Process(target=add_evens, args=(shared, part)) for part in chunked(numbers, size)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
        if worker.exitcode != 0:
            raise RuntimeError("a worker process failed")
    return shared.value
