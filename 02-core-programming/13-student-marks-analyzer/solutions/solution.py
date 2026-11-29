"""Worked answers to exercises 1, 3 and 5."""


def second_highest(marks):
    """Exercise 1: the second highest distinct mark, or None if there is only one distinct mark."""
    distinct = sorted(set(marks), reverse=True)
    if len(distinct) < 2:
        return None
    return distinct[1]


def remove_all(marks, value):
    """Exercise 3: a new list without any copy of value (do not remove while looping)."""
    return [mark for mark in marks if mark != value]


def moving_average(marks, window=3):
    """Exercise 5: the average of each run of `window` marks, using slices."""
    if window < 1:
        raise ValueError("window must be 1 or more")
    result = []
    for start in range(len(marks) - window + 1):
        chunk = marks[start:start + window]
        result.append(sum(chunk) / window)
    return result
