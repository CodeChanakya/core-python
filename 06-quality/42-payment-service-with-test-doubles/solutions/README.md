# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 9 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write a `RecordingMailer` with `subjects()`, `sent_to(address)` and `last()`. Test each method.
- **Exercise 3** (Intermediate): Write a `retry(operation, attempts, sleep)` helper that waits 1, 2, 4 seconds between tries and never after the last one. Test it with a `Mock(side_effect=[...])`.
- **Exercise 5** (Intermediate): Write an `ExpiringCache(clock, ttl)` whose entries vanish after `ttl` seconds. Test it with a clock you move by hand.
