# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 6 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `bump(version, part)` for plain `X.Y.Z` strings, without using the `Version` class.
- **Exercise 3** (Intermediate): Write `parse_entry_points(data)` that turns `[project.scripts]` into `(command, module, function)` tuples and rejects bad targets.
- **Exercise 5** (Intermediate): Write `python_ok(spec, version)` for `>=`, `>`, `<=` and `<`, comma separated.
