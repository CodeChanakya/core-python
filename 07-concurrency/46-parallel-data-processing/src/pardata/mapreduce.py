"""Cut the work into chunks, map a function over them in processes, reduce the answers."""
import multiprocessing
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import islice

from .tasks import count_primes, count_words_in_chunk


def make_pool(processes, **options):
    """A pool of processes started with 'spawn': each child is a fresh Python.

    'spawn' is the only method available on Windows and the default on macOS, so code that works with it works everywhere.
    The program that calls this must have its main code under `if __name__ == "__main__":`.
    """
    if processes < 1:
        raise ValueError("processes must be at least 1")
    return ProcessPoolExecutor(max_workers=processes, mp_context=multiprocessing.get_context("spawn"), **options)


def chunked(items, size):
    """Yield lists of at most `size` items: chunked("abcde", 2) gives ['a','b'], ['c','d'], ['e']."""
    if size < 1:
        raise ValueError("size must be at least 1")
    iterator = iter(items)
    while chunk := list(islice(iterator, size)):
        yield chunk


def split_range(limit, parts):
    """Cut 0..limit into `parts` ranges of nearly equal size, as (low, high) pairs that cover it exactly."""
    if limit <= 0:
        return []
    parts = max(1, min(parts, limit))
    size, extra = divmod(limit, parts)
    ranges, start = [], 0
    for index in range(parts):
        end = start + size + (1 if index < extra else 0)
        ranges.append((start, end))
        start = end
    return ranges


def merge_counters(counters):
    """The REDUCE step: many partial Counters become one."""
    total = Counter()
    for counter in counters:
        total.update(counter)
    return total


def top(counter, count):
    """The `count` most common items. Ties are broken alphabetically, so the answer never varies."""
    return sorted(counter.items(), key=lambda pair: (-pair[1], pair[0]))[:max(count, 0)]


def serial_word_count(documents):
    return count_words_in_chunk(documents)


def parallel_word_count(documents, pool, *, chunk_size=5):
    """MAP: each chunk of documents is counted in some process. REDUCE: the partial counts are merged."""
    return merge_counters(pool.map(count_words_in_chunk, chunked(documents, chunk_size)))


def parallel_prime_count(limit, pool, *, parts=8):
    return sum(pool.map(count_primes, split_range(limit, parts)))
