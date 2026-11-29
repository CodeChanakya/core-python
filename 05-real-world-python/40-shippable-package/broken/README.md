# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 not_installed.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Importing a package that is not installed

`not_installed.py`

```text
ModuleNotFoundError: No module named 'wordtools'
Python searched every folder on sys.path and the package is in none of them.
The fix is to install it (pip install .) or to put its folder on sys.path.
```

Python only looks in the folders on `sys.path`. If your package is in none of them, you get `ModuleNotFoundError`, however correct the code is. Installing a package is largely the act of putting its files where Python already looks.

## Comparing version numbers as text

`version_as_text.py`

```text
'1.10.0' < '1.9.0' as text      : True
(1, 10, 0) < (1, 9, 0) as numbers: False
sorted as text   : ['1.10.0', '1.2.0', '1.9.0']
sorted as numbers: ['1.2.0', '1.9.0', '1.10.0']
```

Text is compared one character at a time, so `"1.10.0"` sorts before `"1.9.0"`. Split into numbers first, as the `Version` class does, so `1.10.0` is correctly the newer one.

## Opening a `.toml` file in text mode

`toml_in_text_mode.py`

```text
TypeError: File must be opened in binary mode, e.g. use `open('foo.toml', 'rb')`
opened with 'rb': {'project': {'name': 'demo'}}
```

`tomllib` reads bytes, so it can check the encoding itself. Open the file with `"rb"`. Text mode raises `TypeError` before anything is read.
