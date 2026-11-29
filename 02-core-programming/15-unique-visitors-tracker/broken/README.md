# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 empty_braces.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## `{}` is not an empty set

`empty_braces.py`

```text
Traceback (most recent call last):
  File "empty_braces.py", line 2, in <module>
    visitors.add("asha")
AttributeError: 'dict' object has no attribute 'add'
```

Empty curly braces make an empty *dictionary*. An empty set is `set()`. A set with items is written `{"asha"}`.

## A list cannot be a set item

`list_in_a_set.py`

```text
Traceback (most recent call last):
  File "list_in_a_set.py", line 1, in <module>
    pairs = {[1, 2], [3, 4]}
TypeError: unhashable type: 'list'
```

Set items must be hashable, which means unchangeable. Use tuples: `{(1, 2), (3, 4)}`.

## `remove` on a missing item

`remove_missing.py`

```text
Traceback (most recent call last):
  File "remove_missing.py", line 2, in <module>
    visitors.remove("zoya")
KeyError: 'zoya'
```

`remove` insists the item is there. `discard` does the same job without complaining when it is not.
