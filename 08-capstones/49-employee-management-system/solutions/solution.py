"""Worked answers to exercises 2, 3 and 5. They stand alone."""
from datetime import date, timedelta


def years_between(start, end):
    """Exercise 2: completed years from start to end. 2020-02-29 to 2021-02-28 is 0 (the day has not been reached)."""
    if end < start:
        raise ValueError("end is before start")
    return end.year - start.year - ((end.month, end.day) < (start.month, start.day))


def next_anniversary(hired, on):
    """Exercise 3: the first anniversary on or after `on`, after the hire year. 29 February becomes 28 February in a common year."""
    year = max(on.year, hired.year + 1)
    while True:
        try:
            day = date(year, hired.month, hired.day)
        except ValueError:
            day = date(year, 2, 28)
        if day >= on:
            return day
        year += 1


def business_days_between(start, end):
    """Exercise 5: Monday to Friday days from `start` up to but not including `end`."""
    if end < start:
        raise ValueError("end is before start")
    return sum(1 for offset in range((end - start).days) if (start + timedelta(days=offset)).weekday() < 5)
