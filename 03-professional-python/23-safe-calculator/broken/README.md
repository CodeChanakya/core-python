# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 bare_except_hides_typo.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A bare `except:` hides real bugs

`bare_except_hides_typo.py`

```text
Something went wrong
```

The typo `gts` raises a `NameError`, but the bare `except:` catches **everything**, including mistakes in your own code, and prints a vague message. Always name the error you expect (`except ZeroDivisionError:`), and let the unexpected ones show themselves.

## A general handler placed first

`wrong_order_of_excepts.py`

```text
Some error happened
```

Python checks the `except` blocks from the top and uses the first one that matches. `Exception` matches every ordinary error, so `ZeroDivisionError` never gets its turn. Put the most specific handler first. No error is reported for this mistake.

## Raising something that is not an exception

`raise_a_string.py`

```text
Traceback (most recent call last):
  File "raise_a_string.py", line 3, in <module>
    raise "age cannot be negative"
TypeError: exceptions must derive from BaseException
```

Only exception objects can be raised: `raise ValueError("age cannot be negative")`.
