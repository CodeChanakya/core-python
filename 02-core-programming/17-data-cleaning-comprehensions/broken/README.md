# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 variable_does_not_leak.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## The loop variable lives only inside

`variable_does_not_leak.py`

```text
[0, 1, 4, 9]
Traceback (most recent call last):
  File "variable_does_not_leak.py", line 3, in <module>
    print(n)
NameError: name 'n' is not defined
```

In Python 3 the variable of a comprehension is private to it, so `n` does not exist afterwards. (A plain `for` loop does leave its variable behind.)

## Round brackets make a generator, not a list

`generator_printed.py`

```text
Adults: <generator object <genexpr> at 0x7f97e03eb440>
Traceback (most recent call last):
  File "generator_printed.py", line 4, in <module>
    print("How many?", len(adults))
TypeError: object of type 'generator' has no len()
```

A generator produces values one at a time when asked, so there is nothing to print or count until you loop over it or call `list(...)`. Use `[ ]` when you need the list.

## One bad item stops the whole comprehension

`one_bad_item.py`

```text
Traceback (most recent call last):
  File "one_bad_item.py", line 2, in <module>
    numbers = [int(a) for a in ages]
ValueError: invalid literal for int() with base 10: 'abc'
```

A comprehension has no place to handle an error. Filter first (`if a.isdigit()`) as `to_ints` does, or use a loop with `try` / `except` (Program 23).
