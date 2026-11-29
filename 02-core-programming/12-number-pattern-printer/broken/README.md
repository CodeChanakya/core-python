# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 off_by_one.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## The end of `range` is not included

`off_by_one.py`

```text
1
2
3
4
Done. Did we see 5?
```

`range(1, 5)` stops before 5, so the loop prints 1 to 4. No error appears: the program runs and is wrong by one. For 1 to 5 write `range(1, 6)`, or `range(1, n + 1)` as the patterns do.

## Missing colon after `for`

`missing_colon.py`

```text
  File "missing_colon.py", line 1
    for n in range(3)
SyntaxError: expected ':'
```

Every line that opens a block (`for`, `while`, `if`, `def`) ends with a colon.

## The loop body is not indented

`no_indent.py`

```text
  File "no_indent.py", line 2
    print(n)
IndentationError: expected an indented block after 'for' statement on line 1
```

The indent is how Python knows which lines belong to the loop. An empty body is not allowed.
