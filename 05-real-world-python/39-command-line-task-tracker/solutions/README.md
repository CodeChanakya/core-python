# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 5 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write a `percent` argument type that accepts 0 to 100, and a small parser that uses it.
- **Exercise 3** (Intermediate): Pull the level choice out of `setup_logging` into a pure function `level_for(verbosity, quiet)` and test it.
- **Exercise 5** (Intermediate): Write a logging `Handler` that stores messages in a list. Use it to test that `add` logs "added task".
