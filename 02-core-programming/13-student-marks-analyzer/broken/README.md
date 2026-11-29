# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 index_out_of_range.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## One position past the end

`index_out_of_range.py`

```text
Traceback (most recent call last):
  File "index_out_of_range.py", line 2, in <module>
    print("Last mark:", marks[len(marks)])
IndexError: list index out of range
```

A list of 3 has positions 0, 1 and 2. `marks[3]` does not exist. Use `marks[-1]` for the last item, or `marks[len(marks) - 1]`.

## Two names, one list

`two_names_one_list.py`

```text
marks : [92, 75, 59, 100]
backup: [92, 75, 59, 100]
```

`backup = marks` copies the *name*, not the list, so both names point at the same list. Adding to one changes the other, and nothing is reported. Make a real copy with `list(marks)` or `marks.copy()` or `marks[:]`.

## `sort()` returns `None`

`sort_returns_none.py`

```text
Sorted marks: None
Traceback (most recent call last):
  File "sort_returns_none.py", line 4, in <module>
    print("How many?", len(marks))
TypeError: object of type 'NoneType' has no len()
```

`list.sort()` changes the list in place and gives back `None` to show it. Assigning that back throws the list away. Use `marks.sort()` on its own line, or `sorted(marks)` when you want a new list.
