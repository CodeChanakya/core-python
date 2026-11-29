# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 package_not_installed.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## The package is not installed in *this* Python

`package_not_installed.py`

```text
Traceback (most recent call last):
  File "package_not_installed.py", line 1, in <module>
    import surely_not_installed_package
ModuleNotFoundError: No module named 'surely_not_installed_package'
```

This is the single most common beginner error with packages. Either it was never installed, or it was installed into a **different** Python than the one running your script (often because the virtual environment was not activated). Activate the right environment, then run `pip install name`.

## Comparing version numbers as text

`versions_as_text.py`

```text
Installed 1.9 is new enough for 1.10
```

As text, `"1.9"` is greater than `"1.10"` because `"9"` comes after `"1"`. As numbers, 1.10 is the newer release. No error is raised, only a wrong answer. Convert each part to an integer first, as `version_tuple` does.

## Looking inside an environment that does not exist

`environment_not_there.py`

```text
Traceback (most recent call last):
  File "environment_not_there.py", line 4, in <module>
    print(os.listdir(".venv/bin"))
FileNotFoundError: [Errno 2] No such file or directory: '.venv/bin'
```

The path points into a virtual environment that was never created in this folder (or, on Windows, one whose files live under `Scripts`, not `bin`). Create it first with `python -m venv .venv`, and build paths with `projectsetup.python_in`.
