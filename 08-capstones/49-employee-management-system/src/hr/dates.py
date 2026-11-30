"""Date helpers. A date is a datetime.date, never text, until the moment it is written to a file."""
import calendar
from datetime import date


def is_leap(year):
    return calendar.isleap(year)


def anniversary_in(hired, year):
    """The day in `year` that counts as the anniversary of `hired`. 29 February becomes 28 February in a common year."""
    if hired.month == 2 and hired.day == 29 and not is_leap(year):
        return date(year, 2, 28)
    return date(year, hired.month, hired.day)


def completed_months(start, end):
    """Whole months from `start` to `end`: the day of the month must have been reached. Jan 31 to Feb 28 is 0 months."""
    if end < start:
        raise ValueError("end is before start")
    months = (end.year - start.year) * 12 + end.month - start.month
    return months - (1 if end.day < start.day else 0)


def tenure(start, end):
    """(whole years, whole months left over) between two dates."""
    return divmod(completed_months(start, end), 12)


def next_anniversary(hired, on):
    """The first anniversary of `hired` that falls on or after `on`, and how many years it will be."""
    for year in (on.year, on.year + 1):
        candidate = anniversary_in(hired, year)
        if candidate >= on and year > hired.year:
            return candidate, year - hired.year
    return anniversary_in(hired, max(on.year + 1, hired.year + 1)), max(on.year + 1, hired.year + 1) - hired.year
