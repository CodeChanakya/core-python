# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 string_is_immutable.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Changing a letter in place

`string_is_immutable.py`

```text
Traceback (most recent call last):
  File "string_is_immutable.py", line 2, in <module>
    word[0] = "J"
TypeError: 'str' object does not support item assignment
```

A string can never be changed. Every method that seems to change it builds a *new* string. To get "Jython", build it: `"J" + word[1:]`.

## Slices stop *before* the end

`slice_off_by_one.py`

```text
Wanted 'Pyth': Pyt
word[0:4]    : Pyth
word[4]      : o
Traceback (most recent call last):
  File "slice_off_by_one.py", line 5, in <module>
    print("word[6]      :", word[6])
IndexError: string index out of range
```

`word[0:4]` holds positions 0, 1, 2, 3. The end is never included, which makes `word[:n]` give exactly `n` characters and makes neighbouring slices fit together. But a single index past the end is an error, while a slice past the end is quietly shortened.

## Calling a method and ignoring the answer

`forgot_the_result.py`

```text
'  asha  '
```

`name.strip()` returns a new string and leaves `name` alone. The line does its work and the result is thrown away. Write `name = name.strip()` to keep it.
