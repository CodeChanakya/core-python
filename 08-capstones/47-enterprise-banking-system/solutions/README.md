# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 14 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `parse_amount(text)` yourself: "12.5" gives 1250, and zero, negatives, three decimals and junk are refused. Do not use `float`.
- **Exercise 3** (Intermediate): Write `top_balances(conn, count)`: the richest accounts, biggest first, ties by id. The count must be a parameter, not pasted into the SQL.
- **Exercise 5** (Intermediate): Write `transfer_all_or_nothing(conn, moves)` for a list of `(source, target, cents)`: if any move fails, none of them happens.
