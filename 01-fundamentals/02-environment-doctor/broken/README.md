# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 old_python.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Comparing versions as text

`old_python.py`

```text
3.9 is newer than 3.12? True
```

The program runs, and it gives the wrong answer, which is the dangerous kind of bug. Text is compared character by character, and `"9"` sorts after `"1"`. Compare numbers instead: `(3, 9) < (3, 12)`.

## A misspelled module

`import_typo.py`

```text
Traceback (most recent call last):
  File "import_typo.py", line 1, in <module>
    import jsno
ModuleNotFoundError: No module named 'jsno'
```

Python searches its path for a file or package with that exact name and finds none. The same message appears when a package is not installed, which is why this check matters.

## A misspelled attribute

`wrong_command.py`

```text
You are running Python 3
Traceback (most recent call last):
  File "wrong_command.py", line 4, in <module>
    print(sys.version_info.mayor)
AttributeError: 'sys.version_info' object has no attribute 'mayor'. Did you mean: 'major'?
```

`major` exists on `sys.version_info`, `mayor` does not. The first line runs and prints before the second line fails, so you see partial output and then the error.
