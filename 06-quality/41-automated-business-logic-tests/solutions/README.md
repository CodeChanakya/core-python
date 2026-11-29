# Solutions

One way to do exercises 2, 3, 5. `solution.py` holds the code and `test_solution.py` holds 18 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `loyalty_discount(subtotal, points)`: 0% under 100 points, 5% from 100, 10% from 500. Test every boundary with `parametrize`.
- **Exercise 3** (Intermediate): Write `latest_receipt(folder)` that returns the highest-numbered receipt file name. Test it with a fixture built on `tmp_path`.
- **Exercise 5** (Intermediate): Write `split_evenly(total, people)`: split an amount into cents so the parts add up exactly. 10.00 between 3 gives 3.34, 3.33, 3.33.
