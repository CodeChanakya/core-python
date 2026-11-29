"""Worked answers to exercises 2, 3 and 5."""
import re
from datetime import datetime, timedelta

EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
DURATION = re.compile(r"""
    (?:(?P<hours>\d+)h)?\s*
    (?:(?P<minutes>\d+)m)?\s*
    (?:(?P<seconds>\d+)s)?
""", re.VERBOSE)


def find_emails(text):
    """Exercise 2: every e-mail address in the text, in order."""
    return EMAIL.findall(text)


def parse_duration(text):
    """Exercise 3: '1h 30m 15s' -> 5415 seconds. Each part is optional, but something must match."""
    match = DURATION.fullmatch(text.strip())
    if match is None or not text.strip():
        raise ValueError(f"not a duration: {text!r}")
    hours, minutes, seconds = (int(match[name] or 0) for name in ("hours", "minutes", "seconds"))
    return hours * 3600 + minutes * 60 + seconds


def bursts(times, seconds):
    """Exercise 5: group sorted datetimes so that each time is within `seconds` of the one before it."""
    groups = []
    for moment in times:
        if groups and moment - groups[-1][-1] <= timedelta(seconds=seconds):
            groups[-1].append(moment)
        else:
            groups.append([moment])
    return groups
