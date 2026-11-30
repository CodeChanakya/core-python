"""Functions that run INSIDE the child processes.

They must be defined at the top level of a module, so a child can find them by name.
Their arguments and return values must be picklable.
"""
import os
import re
from collections import Counter

WORD = re.compile(r"[a-z']+")
REMEMBERED = []                      # used to show that a child process has its own copy of every global
_barrier = None


def init_worker(barrier):
    """Runs once in each child when the pool starts it: keeps a barrier that all the children share."""
    global _barrier
    _barrier = barrier


def count_words(text):
    return Counter(WORD.findall(text.lower()))


def count_words_in_chunk(texts):
    total = Counter()
    for text in texts:
        total.update(count_words(text))
    return total


def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    divisor = 5
    while divisor * divisor <= n:
        if n % divisor == 0 or n % (divisor + 2) == 0:
            return False
        divisor += 6
    return True


def count_primes(bounds):
    """How many primes in [lo, hi). Takes one tuple, so it works with pool.map."""
    low, high = bounds
    return sum(1 for n in range(max(low, 2), high) if is_prime(n))


def pid_of(_):
    return os.getpid()


def square_unless_three(n):
    if n == 3:
        raise ValueError("three is not allowed")
    return n * n


def meet(_):
    """Wait until every child has reached this line, then report who we are."""
    _barrier.wait()
    return os.getpid()


def remember(item):
    REMEMBERED.append(item)
    return len(REMEMBERED)


def bump(counter, times):
    """Add 1 to a shared counter `times` times. The lock makes each read-add-write indivisible."""
    for _ in range(times):
        with counter.get_lock():
            counter.value += 1
