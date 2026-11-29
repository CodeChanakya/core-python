# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 generator_used_twice.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A generator can be read only once

`generator_used_twice.py`

```text
Total: 30
Largest: nothing left
```

The first call, `sum(stream)`, consumed every value. The second finds nothing, and `max` gives the default. No error is raised. If you need the values twice, store them with `list(...)` or call the generator function again to get a fresh one.

## A list is iterable, not an iterator

`not_an_iterator.py`

```text
Traceback (most recent call last):
  File "not_an_iterator.py", line 2, in <module>
    print(next(numbers))
TypeError: 'list' object is not an iterator
```

`for` works on a list because it calls `iter()` for you. `next()` needs an iterator, which you get with `iter(numbers)`.

## `return` instead of `yield`

`return_instead_of_yield.py`

```text
Traceback (most recent call last):
  File "return_instead_of_yield.py", line 6, in <module>
    print(list(countdown(3)))
TypeError: 'int' object is not iterable
```

`return` ends the function with one value, so this is an ordinary function that gives back `3`, and `list(3)` fails. `yield` pauses the function and gives a value, then carries on.
