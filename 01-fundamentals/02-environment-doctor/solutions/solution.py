"""Worked answers to exercises 2, 4 and 5."""
import sys

from env_doctor import Check, check_module


def check_encoding(encoding=None):
    """Exercise 2: Python should read and write text as UTF-8."""
    encoding = (encoding or sys.stdout.encoding or "").lower().replace("-", "")
    ok = encoding == "utf8"
    return Check("Text output uses UTF-8", ok, "" if ok else "Set PYTHONUTF8=1 in your environment.")


def check_all_modules(names, find_spec=None):
    """Exercise 4: check any list of modules and return the names that are missing."""
    kwargs = {} if find_spec is None else {"find_spec": find_spec}
    return [name for name in names if not check_module(name, "", **kwargs).ok]


def summary_line(checks):
    """Exercise 5: one line such as '2/3 ok', for a status bar."""
    return f"{sum(1 for c in checks if c.ok)}/{len(checks)} ok"
