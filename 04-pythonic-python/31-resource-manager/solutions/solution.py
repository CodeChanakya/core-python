"""Worked answers to exercises 2, 4 and 5."""
import contextlib


class Indent:
    """Exercise 2: a manager that makes a list of lines indent more inside the block."""

    def __init__(self, lines):
        self.lines = lines
        self.level = 0

    def add(self, text):
        self.lines.append("    " * self.level + text)

    def __enter__(self):
        self.level += 1
        return self

    def __exit__(self, error_type, error, traceback):
        self.level -= 1
        return False


@contextlib.contextmanager
def changed_value(holder, key, new_value):
    """Exercise 4: set holder[key] for the block, then put the old value back (or remove the key if it was new)."""
    missing = object()                       # a marker that cannot be confused with any real value
    old = holder.get(key, missing)
    holder[key] = new_value
    try:
        yield holder
    finally:
        if old is missing:
            del holder[key]
        else:
            holder[key] = old


@contextlib.contextmanager
def counted(counter, name):
    """Exercise 5: add 1 to counter[name] when the block starts and subtract it when the block ends."""
    counter[name] = counter.get(name, 0) + 1
    try:
        yield counter[name]
    finally:
        counter[name] -= 1
