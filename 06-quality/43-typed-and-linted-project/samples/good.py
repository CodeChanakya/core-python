"""A small file with hints that are right, and nothing for ruff to complain about."""
from collections.abc import Sequence


def average(values: Sequence[float]) -> float | None:
    """The average, or None for an empty list."""
    if not values:
        return None
    return sum(values) / len(values)


def describe(values: Sequence[float]) -> str:
    result = average(values)
    if result is None:                 # the check narrows `float | None` to `float` below
        return "nothing to average"
    return f"average {result:.1f}"
