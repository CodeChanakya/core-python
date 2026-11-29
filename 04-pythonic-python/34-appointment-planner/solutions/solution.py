"""Worked answers to exercises 2, 3 and 5."""
from datetime import date, timedelta


def age_on(birthday, today):
    """Exercise 2: age in whole years on a given day."""
    years = today.year - birthday.year
    if (today.month, today.day) < (birthday.month, birthday.day):
        years -= 1
    return years


def working_days_between(start, end):
    """Exercise 3: how many Monday-to-Friday days from start up to but not including end."""
    count = 0
    day = start
    while day < end:
        if day.weekday() < 5:
            count += 1
        day += timedelta(days=1)
    return count


def weekly_dates(first, weeks):
    """Exercise 5: the same weekday for `weeks` weeks in a row, starting at `first`."""
    return [first + timedelta(weeks=n) for n in range(weeks)]
