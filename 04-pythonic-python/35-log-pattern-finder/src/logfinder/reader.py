"""Reading a log lazily, and small filters that can be chained."""
from .entries import parse_line
from .patterns import compiled, literal


def read_entries(path, bad_lines=None):
    """A generator: it reads one line at a time and yields entries as they are found.

    The `with` block closes the file when the generator is finished or closed.
    Damaged line numbers are added to `bad_lines`, if a list is given.
    """
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            if not line.strip():
                continue
            entry = parse_line(line)
            if entry is None:
                if bad_lines is not None:
                    bad_lines.append(number)
            else:
                yield entry


def at_least(entries, level):
    return (e for e in entries if e.level >= level)


def in_modules(entries, *modules):
    wanted = set(modules)
    return (e for e in entries if e.module in wanted)


def between(entries, start, end):
    """Entries from start up to, but not including, end."""
    return (e for e in entries if start <= e.when < end)


def matching(entries, pattern, ignore_case=False):
    """Entries whose message contains something that fits the regular expression."""
    regex = compiled(pattern, ignore_case)
    return (e for e in entries if regex.search(e.message))


def containing(entries, text):
    """Entries whose message contains this exact text, even if it has symbols such as . or ?"""
    regex = literal(text)
    return (e for e in entries if regex.search(e.message))
