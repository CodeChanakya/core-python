# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 patch_wrong_place.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Patching the wrong name

`patch_wrong_place.py`

```text
patched time.sleep, wait() used the replacement: False
patched the name wait() looks up      : True
Patch the name where it is USED, not where it was defined.
```

`from time import sleep` copies the name into your module. Patching `time.sleep` afterwards changes the original, not your copy, so your code still sleeps for real. Patch the name **where it is used**.

## A mock that accepts anything

`mock_accepts_anything.py`

```text
plain Mock, wrong method name  : accepted, no error
autospec, wrong method name: AttributeError
autospec, wrong arguments  : TypeError
```

A plain `Mock` has every method and takes every argument, so a misspelt method passes the test and fails in production. `create_autospec` copies the real signature, so a wrong name or wrong arguments fail immediately.

## The real clock inside a test

`real_clock_in_test.py`

```text
with the real clock: AssertionError, a test cannot know the time in advance
with a fixed clock : passes today, tomorrow and in ten years
```

Code that calls `datetime.now()` itself gives a different answer every minute, so a test cannot state what it expects. Hand the clock in, and the test hands in a fixed one.
