# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 unclosed_bracket.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A bracket that never closes

`unclosed_bracket.py`

```text
  File "unclosed_bracket.py", line 3
    print(make_banner("Hi"
SyntaxError: '(' was never closed
```

Python 3.10 and newer point at the bracket that was opened and never closed. Older versions pointed at a later line, so if an error names a line that looks fine, look at the lines above it too.

## A missing argument

`missing_argument.py`

```text
Traceback (most recent call last):
  File "missing_argument.py", line 4, in <module>
    print(greet())
TypeError: greet() missing 1 required positional argument: 'name'
```

`name` has no default, so a call must give it. `language` has a default, so it may be left out. The message says exactly which one is missing.

## Printing is not returning

`print_trap.py`

```text
42
The result is None
```

`double` prints the answer and returns nothing, and a function that returns nothing gives `None`. The first line is printed by the function. The second shows the `None`. Use `return` when another line needs the value.
