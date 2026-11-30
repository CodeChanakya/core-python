# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 9 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `parallel_map(func, items, workers)`: like `map()`, on threads, results in input order, errors raised on the calling thread.
- **Exercise 3** (Intermediate): Write a `Tally` class that counts keys from many threads without losing a count. Prove it with 8 threads.
- **Exercise 5** (Intermediate): Write `run_limited(tasks, limit)` that never runs more than `limit` callables at once, and returns the most that did. Use `threading.Semaphore`.
