# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 9 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `chunked(items, size)`, a generator that yields lists of at most `size` items. It must work on a generator too.
- **Exercise 3** (Intermediate): Write `parallel_sum_of_squares(numbers, processes, chunk_size)` with a pool: map over chunks, then add the partial sums. Prove it equals `sum(n*n ...)`.
- **Exercise 5** (Intermediate): Write `count_evens_shared(numbers, processes)`: each process counts the evens in its share and adds them to one shared `multiprocessing.Value`. The total must always be exact.
