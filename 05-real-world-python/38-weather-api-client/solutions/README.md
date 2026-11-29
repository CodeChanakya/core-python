# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 5 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `build_url(base, path, **params)` that encodes the query safely and leaves out `None` values.
- **Exercise 3** (Intermediate): Write `backoff_delays(retries, first, factor, maximum)`. Why cap the delay?
- **Exercise 5** (Intermediate): Write `parse_retry_after(value)` for the `Retry-After` header.
