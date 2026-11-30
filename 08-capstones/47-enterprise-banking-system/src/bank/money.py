"""Money is a whole number of cents. Text such as "12.50" is parsed with Decimal, never with float."""
from decimal import Decimal, InvalidOperation

from .errors import InvalidAmount

MAX_CENTS = 10**12                               # ten billion in the currency: a sanity limit


def parse_amount(text):
    """'12.50' -> 1250, '7' -> 700, '0.05' -> 5. Rejects negatives, zero, 3 decimals, junk, NaN and infinity."""
    if not isinstance(text, str):
        raise InvalidAmount(f"amount must be text, not {type(text).__name__}")
    cleaned = text.strip().replace(",", "")
    try:
        value = Decimal(cleaned)
    except InvalidOperation:
        raise InvalidAmount(f"{text!r} is not an amount") from None
    if not value.is_finite():
        raise InvalidAmount(f"{text!r} is not an amount")
    if value <= 0:
        raise InvalidAmount("amount must be more than zero")
    cents = value * 100
    if cents != cents.to_integral_value():
        raise InvalidAmount("amount has more than 2 decimal places")
    if cents > MAX_CENTS:
        raise InvalidAmount("amount is too large")
    return int(cents)


def check_cents(cents):
    """Return `cents` if it is a positive int (a bool is not accepted), otherwise raise InvalidAmount."""
    if isinstance(cents, bool) or not isinstance(cents, int):
        raise InvalidAmount(f"cents must be a whole number, not {type(cents).__name__}")
    if cents <= 0:
        raise InvalidAmount("amount must be more than zero")
    if cents > MAX_CENTS:
        raise InvalidAmount("amount is too large")
    return cents


def format_cents(cents):
    """1250 -> '12.50', 123456789 -> '1,234,567.89', -5 -> '-0.05'."""
    sign = "-" if cents < 0 else ""
    whole, part = divmod(abs(cents), 100)
    return f"{sign}{whole:,}.{part:02d}"
