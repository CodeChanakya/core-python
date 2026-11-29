# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 missing_key.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Asking for a key that is not there

`missing_key.py`

```text
Traceback (most recent call last):
  File "missing_key.py", line 2, in <module>
    print(book["Bilal"])
KeyError: 'Bilal'
```

Square brackets insist the key exists. Use `book.get("Bilal")` for `None`, or `book.get("Bilal", "no number")` for your own default, or test with `if "Bilal" in book`.

## Deleting from a dict while looping over it

`change_while_looping.py`

```text
Traceback (most recent call last):
  File "change_while_looping.py", line 2, in <module>
    for name in book:
RuntimeError: dictionary changed size during iteration
```

Python stops you because the dict would change size mid-loop. Loop over a copy, such as `list(book)`, or build a new dict with a comprehension.

## A list as a key

`list_as_key.py`

```text
Traceback (most recent call last):
  File "list_as_key.py", line 2, in <module>
    visits[["Pune", "Delhi"]] = 2
TypeError: unhashable type: 'list'
```

Keys must be hashable, so unchangeable. Use a tuple: `visits[("Pune", "Delhi")] = 2`.
