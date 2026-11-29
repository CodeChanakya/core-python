# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 mixed_indent.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Indentation that does not match

`mixed_indent.py`

```text
  File "mixed_indent.py", line 5
    return result
IndentationError: unindent does not match any outer indentation level
```

The `return` is indented by six spaces, which matches neither the `for` (four) nor its body (eight). Python cannot tell which block it belongs to. Use four spaces everywhere, and let your editor do it.

## `=` where `==` was meant

`equals_in_if.py`

```text
  File "equals_in_if.py", line 2
    if age = 18:
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

`=` stores a value and `==` compares two values. Python refuses to treat a store as a question, which spares you a bug that other languages allow.

## Nothing runs, even the lines before the mistake

`runs_then_fails.py`

```text
  File "runs_then_fails.py", line 3
    print("Step 3: and this one is not"
SyntaxError: '(' was never closed
```

Python reads and checks the whole file before it runs any of it. You see no "Step 1" or "Step 2", because the file was rejected as a whole. Compare this with `wrong_name.py` in Program 1, where the first line did run.
