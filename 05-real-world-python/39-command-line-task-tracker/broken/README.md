# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 missing_required_argument.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A required argument that was not given

`missing_required_argument.py`

```text
argparse ended the program with exit code 2
usage: greet [-h] name
greet: error: the following arguments are required: name
```

`argparse` prints a usage message and a reason to the error stream, then ends the program with exit code 2. In the tracker, `main` catches the problem and returns 2 instead, so a test can check it.

## An option without `type=`

`forgot_type.py`

```text
count is '10'
is 10 smaller than 9? True
Traceback (most recent call last):
  File "forgot_type.py", line 9, in <module>
    print(args.count + 1)
TypeError: can only concatenate str (not "int") to str
```

Every command-line value arrives as text. Without `type=int`, `"10"` is compared as text (it sorts before `"9"`) and `+ 1` raises `TypeError`. A `type=` function also gives a clear message for bad input.

## Configuring logging after the first message

`logging_setup_ignored.py`

```text
Three messages are logged: a warning, then basicConfig(DEBUG), then a debug message.
Only the first appears below (logging writes to stderr).
WARNING:root:first call
```

`logging.warning` quietly sets up the root logger the first time it is called. A later `basicConfig` then does nothing, so the debug message never shows. Configure logging once, before the first message (or pass `force=True`).
