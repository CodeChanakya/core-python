# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 wrapper_returns_nothing.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## The wrapper forgot to return

`wrapper_returns_nothing.py`

```text
None
```

The decorated function ran, but the wrapper discarded its answer, so every call gives `None`. No error is raised. A wrapper must `return function(*args, **kwargs)`.

## The decorated function loses its identity

`name_is_lost.py`

```text
wrapper
None
```

The name `add` now refers to the wrapper, so the name and docstring are the wrapper's. Debuggers, logs and help text all show `wrapper`. Put `@functools.wraps(function)` on the wrapper.

## A decorator with arguments used without brackets

`forgot_the_brackets.py`

```text
Traceback (most recent call last):
  File "forgot_the_brackets.py", line 12, in <module>
    print(add(1, 2))
TypeError: retry.<locals>.decorator() takes 1 positional argument but 2 were given
```

`@retry` passes the function to `retry` as `times`, so `add` becomes the inner `decorator` function, which takes one argument. Write `@retry()` or `@retry(times=3)` for decorators that are built by calling.
