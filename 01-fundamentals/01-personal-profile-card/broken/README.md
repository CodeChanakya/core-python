# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 missing_quote.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A missing closing quote

`missing_quote.py`

```text
  File "missing_quote.py", line 1
    print("Hello, Python)
SyntaxError: unterminated string literal (detected at line 1)
```

The string starts with a quote and never ends. Python reads to the end of the line, finds no closing quote, and stops before running anything. Every line that fails to parse stops the whole file.

## A misspelled name

`wrong_name.py`

```text
Traceback (most recent call last):
  File "wrong_name.py", line 2, in <module>
    print("Hello, " + nane)
NameError: name 'nane' is not defined. Did you mean: 'name'?
```

The first line is fine and runs. The second asks for `nane`, which was never given a value. This is a *runtime* error: Python found out only when it reached that line.

## Text plus a number

`text_plus_number.py`

```text
Traceback (most recent call last):
  File "text_plus_number.py", line 2, in <module>
    print("Age: " + age)
TypeError: can only concatenate str (not "int") to str
```

Python will not guess whether `+` means "add" or "join". Convert the number first: `"Age: " + str(age)`, or use an f-string as the card does.
