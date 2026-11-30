# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 7 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `retry_delays(base, attempts)`: the waits between attempts, doubling each time. Four attempts have three waits.
- **Exercise 3** (Intermediate): Write `gather_limited(factories, limit)`: run the coroutines at most `limit` at a time, and return the results in the order of the factories.
- **Exercise 5** (Intermediate): Write a `SafeCounter` class that many threads can add to without losing updates, and test it with a `threading.Barrier`.
