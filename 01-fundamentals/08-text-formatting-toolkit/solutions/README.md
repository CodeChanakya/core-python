# Solutions

One way to do exercises 2, 4, 6. `solution.py` holds the code and `test_solution.py` holds 6 tests that prove it works.

```
./run.sh --solutions
```

Yours may look different and still be right. If your tests pass, it is right.

- **Exercise 2** (Beginner): Write `initials(name)`: `"asha kumari verma"` gives `"A.K.V."`.
- **Exercise 4** (Intermediate): Write `truncate(text, limit)` that ends in `...` when it cuts something, and never returns more than `limit` characters.
- **Exercise 6** (Challenge): Write `caesar(text, shift)`: shift every letter along the alphabet, keep case, leave other characters, and make `caesar(caesar(t, 7), -7)` give `t` back.
