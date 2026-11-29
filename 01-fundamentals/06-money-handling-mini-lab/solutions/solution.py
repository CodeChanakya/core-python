"""Worked answers to exercises 2, 4 and 6."""
from decimal import Decimal

from money import format_paise, split_bill


def is_close(a, b, tolerance=1e-9):
    """Exercise 2: compare two floats the way you must: by a tolerance, never with ==."""
    return abs(a - b) <= tolerance


def exact_total(prices):
    """Exercise 4: add prices given as text, exactly. exact_total(['0.10'] * 100) is Decimal('10.00')."""
    return sum((Decimal(price) for price in prices), Decimal("0.00"))


def split_with_names(total_paise, names):
    """Exercise 6: split a bill and say who pays what, as text such as 'Asha: 333.34'."""
    shares = split_bill(total_paise, len(names))
    return [f"{name}: {format_paise(share)}" for name, share in zip(names, shares)]
