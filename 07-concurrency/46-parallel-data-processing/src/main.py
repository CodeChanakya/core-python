"""Eight demos of multiprocessing. Every answer is the same on every machine; nothing prints a time."""
import multiprocessing
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))           # so the children can import `pardata` too

from pardata import tasks
from pardata.corpus import make_corpus
from pardata.mapreduce import (chunked, make_pool, parallel_prime_count, parallel_word_count, serial_word_count,
                               split_range, top)


def main():
    corpus = make_corpus(40, 500)
    print("1. Count the words of 40 documents, on 2 processes")
    with make_pool(2) as pool:
        parallel = parallel_word_count(corpus, pool, chunk_size=5)
    serial = serial_word_count(corpus)
    print("   words in total :", sum(parallel.values()), "| different words:", len(parallel))
    for word, number in top(parallel, 5):
        print(f"   {word:<8}{number:>6}")
    print("   same answer as one process, counted serially:", parallel == serial)
    print()

    print("2. How the work is cut up")
    print("   chunked(range(10), 4) :", list(chunked(range(10), 4)))
    print("   split_range(10, 3)    :", split_range(10, 3))
    print("   split_range(100000, 4):", split_range(100000, 4))
    print()

    with make_pool(2) as pool:
        print("3. Primes below 200,000, in 8 ranges on 2 processes")
        found = parallel_prime_count(200_000, pool, parts=8)
        print("   parallel:", found, "| serial:", tasks.count_primes((0, 200_000)))
        print()

        print("4. The work really ran in other processes")
        pids = set(pool.map(tasks.pid_of, range(8)))
        print("   the parent is not one of them:", os.getpid() not in pids)
        print("   no more than 2 different workers:", 1 <= len(pids) <= 2)
        print()

        print("5. An error in a child comes back to the parent")
        try:
            list(pool.map(tasks.square_unless_three, range(6)))
        except ValueError as error:
            print("   ValueError:", error)
        print("   and the pool is still usable:", list(pool.map(tasks.square_unless_three, [1, 2])))
        print()

    print("6. Memory is NOT shared")
    with make_pool(1) as pool:
        print("   the child's list grows       :", [pool.submit(tasks.remember, item).result() for item in "abc"])
    print("   the parent's list afterwards :", tasks.REMEMBERED)
    print()

    print("7. A counter that IS shared, with a lock: 4 processes x 250 increments")
    context = multiprocessing.get_context("spawn")
    counter = context.Value("i", 0)
    workers = [context.Process(target=tasks.bump, args=(counter, 250)) for _ in range(4)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    print("   total:", counter.value)
    print()

    print("8. Two processes meet at a barrier shared between them")
    barrier = context.Barrier(2, timeout=60)
    with make_pool(2, initializer=tasks.init_worker, initargs=(barrier,)) as pool:
        first, second = pool.submit(tasks.meet, 1), pool.submit(tasks.meet, 2)
        print("   both got past it, on different processes:", first.result() != second.result())


if __name__ == "__main__":              # REQUIRED with spawn: every child re-imports this file, and must not start the demo again
    main()
