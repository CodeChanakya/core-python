# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 19 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `average(values)` and `percent_change(old, new)` with full hints. Both return `float | None`. Check them with `mypy --strict`.
- **Exercise 3** (Intermediate): Write two generic functions with the 3.12 syntax: `chunks[T]` (split a list into pieces of a given size) and `unique[T]` (remove duplicates, keep the order).
- **Exercise 5** (Intermediate): Write `parse_row(raw)` that checks a `dict[str, str]` and returns a `TypedDict` whose `kind` is `Literal["income", "expense"]`.
