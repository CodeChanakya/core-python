# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 mixed_types.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Sorting numbers together with text

`mixed_types.py`

```text
Traceback (most recent call last):
  File "mixed_types.py", line 2, in <module>
    print(sorted(values))
TypeError: '<' not supported between instances of 'str' and 'int'
```

Python will not guess whether 3 comes before "two". Make the items comparable first, for example `sorted(values, key=str)`, or clean the data.

## `return` inside a lambda

`lambda_with_return.py`

```text
  File "lambda_with_return.py", line 1
    double = lambda n: return n * 2
SyntaxError: invalid syntax
```

A lambda is one **expression** and returns its value by itself: `lambda n: n * 2`. For anything with statements, use `def`.

## Calling the key function instead of passing it

`key_is_called.py`

```text
Traceback (most recent call last):
  File "key_is_called.py", line 2, in <module>
    print(sorted(words, key=len()))
TypeError: len() takes exactly one argument (0 given)
```

`key=len` hands Python the function so it can call it on each item. `key=len()` tries to call it right now with no argument.
