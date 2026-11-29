"""Worked answers to exercises 2, 3 and 5. Each one is tested with pytest in test_solution.py."""
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal
from pathlib import Path

CENT = Decimal("0.01")


def loyalty_discount(subtotal, points):
    """Exercise 2: 0% under 100 points, 5% from 100 to 499 points, 10% from 500 points. Returns the amount off."""
    if points < 0:
        raise ValueError("points cannot be negative")
    percent = Decimal("10") if points >= 500 else Decimal("5") if points >= 100 else Decimal("0")
    return (Decimal(subtotal) * percent / 100).quantize(CENT, rounding=ROUND_HALF_UP)


def latest_receipt(folder):
    """Exercise 3: the name of the receipt with the highest number, or None when there are none."""
    names = sorted(path.name for path in Path(folder).glob("receipt-*.txt"))
    return names[-1] if names else None


def split_evenly(total, people):
    """Exercise 5: split an amount into cents so the parts add up exactly. Earlier people get the extra cent."""
    if people < 1:
        raise ValueError("people must be at least 1")
    cents = int((Decimal(total) / CENT).to_integral_value(rounding=ROUND_DOWN))
    base, extra = divmod(cents, people)
    return [Decimal(base + (1 if i < extra else 0)) * CENT for i in range(people)]
