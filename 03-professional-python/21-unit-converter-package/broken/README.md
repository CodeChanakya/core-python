# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 module_not_found.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## The module name is wrong or not on the path

`module_not_found.py`

```text
Traceback (most recent call last):
  File "module_not_found.py", line 1, in <module>
    import converters
ModuleNotFoundError: No module named 'converters'
```

Python looks in the script's own folder, in the folders on `PYTHONPATH` and in the installed packages. A typo, a missing install or a folder that is not on that list all end here. `run.sh` sets `PYTHONPATH=src` for this program.

## The module exists but the name does not

`cannot_import_name.py`

```text
Traceback (most recent call last):
  File "cannot_import_name.py", line 1, in <module>
    from math import squareroot
ImportError: cannot import name 'squareroot' from 'math' (unknown location)
```

The `import` itself worked; what you asked for inside it is missing. Check the spelling (`sqrt`, not `squareroot`) and read the module's own list of names.

## A relative import in a file that was run directly

`relative_import_in_a_script.py`

```text
Traceback (most recent call last):
  File "relative_import_in_a_script.py", line 1, in <module>
    from . import length
ImportError: attempted relative import with no known parent package
```

`from . import x` means "from this package", and a file run as `python file.py` is not part of any package. Use it only inside a package, and start the program through `python -m` or through a file that imports the package.
