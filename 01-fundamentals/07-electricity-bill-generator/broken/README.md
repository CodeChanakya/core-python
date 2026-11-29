# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 precedence.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Precedence that you did not mean

`precedence.py`

```text
Meant, (price - discount) * 2: 360
Wrote,  price - discount * 2 : 160

-2 ** 2 is -4 and (-2) ** 2 is 4
```

Multiplication and division bind tighter than addition and subtraction, and `**` binds tighter than a unary minus, so `-2 ** 2` is `-(2 ** 2)`. When in doubt, add brackets. They cost nothing and say what you meant.

## `is` is not `==`

`is_for_numbers.py`

```text
a == b: True
a is b: False
```

`==` asks "do these have the same value?" and `is` asks "are these the very same object?" Two equal numbers built separately are two objects, so `is` says `False` even though they are equal. Whether it says `True` for small numbers or for literals depends on how Python saved memory, so never rely on it. Use `is` for `None` and nothing else.

## `/` is not `//`

`division_surprise.py`

```text
full slabs: 2.5
full slabs, as a whole number: 2
units left over: 50
negative numbers round down: -4 and 2
```

`/` always gives a float, even for `250 / 100`. `//` rounds *down*, which for negative numbers means away from zero: `-7 // 2` is `-4`. And `%` follows the same rule, so `-7 % 3` is `2`, not `-1`.
