"""Money is a Decimal with two places, rounded half-up. Never a float."""
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

CENT = Decimal("0.01")


def to_money(value):
    """Turn a string, int or Decimal into a two-place Decimal. A float is refused on purpose."""
    if isinstance(value, float):
        raise TypeError("use a string or Decimal for money, not a float")
    try:
        return Decimal(value).quantize(CENT, rounding=ROUND_HALF_UP)
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError(f"{value!r} is not an amount of money") from None


def fmt(amount):
    """Decimal('1234.5') -> '$1,234.50'"""
    return f"${amount:,.2f}"
