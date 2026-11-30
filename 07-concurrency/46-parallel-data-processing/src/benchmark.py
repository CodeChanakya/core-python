"""Time serial and parallel word counts. The numbers depend on YOUR machine, so nothing else in this program prints them.

    python3 src/benchmark.py
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pardata.corpus import make_corpus
from pardata.mapreduce import make_pool, parallel_word_count, serial_word_count


def main():
    corpus = make_corpus(200, 5000)
    started = time.perf_counter()
    expected = serial_word_count(corpus)
    print(f"serial        {time.perf_counter() - started:6.2f} s")
    for processes in (1, 2, 4):
        with make_pool(processes) as pool:
            started = time.perf_counter()
            counts = parallel_word_count(corpus, pool, chunk_size=10)
            elapsed = time.perf_counter() - started
        print(f"{processes} process(es) {elapsed:6.2f} s   same answer: {counts == expected}")


if __name__ == "__main__":
    main()
