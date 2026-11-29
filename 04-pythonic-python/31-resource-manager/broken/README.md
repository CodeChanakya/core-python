# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 forgot_with.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A file opened without `with`

`forgot_with.py`

```text
Written, but is the file closed? False
What a second reader sees: ''
After close(): 'important text'
```

Written text may still sit in a buffer, so another reader sees an empty file until `close()` runs. If an error happened before `close()`, it would never run. `with open(...) as file:` closes the file for you in every case.

## `__exit__` that returns `True`

`exit_hides_errors.py`

```text
cleaning up
The program carried on, and total is never set
```

Returning a true value from `__exit__` tells Python the error was dealt with, so the `ZeroDivisionError` vanishes and the program carries on as if nothing happened. Return `False` (or nothing) unless you really handled the error.

## A manager with `__enter__` but no `__exit__`

`no_exit_method.py`

```text
Traceback (most recent call last):
  File "no_exit_method.py", line 5, in <module>
    with Resource():
TypeError: 'Resource' object does not support the context manager protocol (missed __exit__ method)
```

Both methods are needed: one to set up and one to clean up. Python checks for them when `with` starts, before the block runs.
