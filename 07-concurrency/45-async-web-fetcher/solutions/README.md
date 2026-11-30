# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 9 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `async def run_all(*coroutines)` that runs them at the same time and returns the results in the order given.
- **Exercise 3** (Intermediate): Write `with_retries(make_attempt, attempts, sleep)` that waits 1, 2, 4 seconds between tries. Hand `sleep` in, so a test does not really wait.
- **Exercise 5** (Intermediate): Write `map_limited(function, items, limit)`: await `function(item)` for every item, never more than `limit` at once, results in order.
