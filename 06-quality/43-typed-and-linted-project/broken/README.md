# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 none_not_checked.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A value that may be None, used as if it never is

`none_not_checked.py`

```text
a known name  : ANA RAO
AttributeError: 'NoneType' object has no attribute 'upper'
With hints (-> str | None) mypy reports [union-attr] on that line before the program runs.
```

`dict.get` returns `None` for a missing key, and `None` has no `.upper()`. The program works until the day a name is missing. With the hint `-> str | None`, `mypy` reports `[union-attr]` before the program runs, and the fix is an `if owner is None` check.

## Type hints are not checked at run time

`hints_are_not_enforced.py`

```text
double(21)   : 42
double('21') : 2121 <- the hint says int, Python did not check
double(2.5)  : 5.0 <- also accepted
double([1])  : [1, 1]
Hints are notes for people and tools. Only mypy turns them into checks.
```

Python ignores hints when it runs. `double("21")` gives `"2121"` and `double([1])` gives `[1, 1]`, with no error. Hints only protect you when `mypy` reads them, so run it, and run it in CI.

## A list as a default argument

`mutable_default.py`

```text
first call : ['pen']
second call: ['pen', 'book'] <- the pen is still there
ruff reports B006 on the def line: the default list is created once and shared by every call.
```

The default list is made once, when the function is defined, so every call that skips `bucket` shares it. `ruff` reports `B006` on the `def` line. The fix is `bucket=None` and `if bucket is None: bucket = []`.
