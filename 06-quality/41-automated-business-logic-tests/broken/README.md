# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 float_money.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Money as a float

`float_money.py`

```text
0.1 + 0.2 == 0.3          : False
0.1 + 0.2                 : 0.30000000000000004
round(2.675, 2) as float  : 2.67 (a shop would charge 2.68)
ten times 0.10            : 0.9999999999999999 | equals 1.0? False
the same with Decimal     : 1.00 | equals 1.00? True
Decimal('2.675') half-up  : 2.68
```

A float stores binary fractions, so `0.1 + 0.2` is not `0.3` and `round(2.675, 2)` gives `2.67`. A test that compares floats with `==` fails at random, and a shop that uses them charges the wrong cents. The engine uses `Decimal` and refuses floats.

## Tests that share state

`shared_state.py`

```text
both tests, in order   : [('test_add_a_pen', 'passed'), ('test_add_a_book', 'failed')]
the book test by itself: [('test_add_a_book', 'passed')]
Same test, same code: it passes or fails depending on what ran before it.
```

A module-level list is shared by every test, so the book test passes alone and fails after the pen test. Results that depend on order are very hard to debug. A fixture builds a fresh object for each test, so each one starts clean.

## A test with no assert

`no_assert.py`

```text
passed  test_total_with_tax_forgot_to_assert
failed  test_total_with_tax_checked
The code is wrong, yet the first test is green: a test with no assert checks nothing.
```

The first test calls the function and checks nothing, so it passes while the code is wrong. A green test only means something if it can fail. Make each test fail once on purpose, by breaking the code, before you trust it.
