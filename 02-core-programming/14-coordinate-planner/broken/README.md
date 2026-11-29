# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 assign_to_tuple.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Changing a tuple item

`assign_to_tuple.py`

```text
Traceback (most recent call last):
  File "assign_to_tuple.py", line 2, in <module>
    point[0] = 10
TypeError: 'tuple' object does not support item assignment
```

Tuples are fixed. To "change" a point, make a new one: `point = (10, point[1])`.

## Names and items do not match

`wrong_unpack_count.py`

```text
Traceback (most recent call last):
  File "wrong_unpack_count.py", line 2, in <module>
    x, y = point
ValueError: too many values to unpack (expected 2)
```

Unpacking needs exactly as many names as items, unless one name has a star (`x, *rest = point`).

## Brackets alone do not make a tuple

`not_a_tuple.py`

```text
int
Traceback (most recent call last):
  File "not_a_tuple.py", line 3, in <module>
    print(len(single))
TypeError: object of type 'int' has no len()
```

`(5)` is just the number 5 in brackets. The comma makes the tuple: `(5,)`.
