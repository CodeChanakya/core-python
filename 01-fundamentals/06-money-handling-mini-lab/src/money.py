"""Exact money handling: Decimal for parsing and rounding, whole paise for keeping."""
from decimal import ROUND_HALF_UP, Decimal

PAISE_PER_RUPEE = 100


def type_name(value):
    """The name of a value's type, such as 'int' or 'str'."""
    return type(value).__name__


def to_paise(text):
    """Turn text such as '19.99' into whole paise (1999), rounding half up.

    The text goes straight into Decimal and never passes through a float,
    so no binary error can creep in. '19.995' is exactly halfway and rounds
    up to 2000.
    """
    rupees = Decimal(str(text).strip())
    return int((rupees * PAISE_PER_RUPEE).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def format_paise(paise):
    """Write whole paise as rupees with two decimals: 123456 -> '1,234.56'."""
    sign = "-" if paise < 0 else ""
    rupees, rest = divmod(abs(paise), PAISE_PER_RUPEE)
    return f"{sign}{rupees:,}.{rest:02d}"


def add_percent(paise, percent):
    """Add a percentage to an amount of paise, rounding half up to a whole paisa."""
    extra = (Decimal(paise) * Decimal(str(percent)) / 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    return paise + int(extra)


def split_bill(total_paise, people):
    """Split a bill between `people` so that the shares add up to exactly the total.

    Everyone pays the same whole number of paise, and the left-over paise
    (fewer than `people` of them) go one each to the first people.
    """
    if people < 1:
        raise ValueError("a bill needs at least one person")
    each, left_over = divmod(total_paise, people)
    return [each + 1 if index < left_over else each for index in range(people)]


def float_sum_error():
    """How far off is 0.1 + 0.2 from 0.3? Returned as exact text, for display."""
    return str(Decimal(0.1 + 0.2) - Decimal("0.3"))
