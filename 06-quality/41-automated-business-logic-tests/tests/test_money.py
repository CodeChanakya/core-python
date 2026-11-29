from decimal import Decimal

import pytest

from pricing.money import fmt, to_money


@pytest.mark.parametrize("value, expected", [
    ("2.675", "2.68"),        # a float would give 2.67
    ("0.005", "0.01"),
    ("0.004", "0.00"),
    ("10", "10.00"),
    (10, "10.00"),
    ("19.999", "20.00"),
    ("-0.005", "-0.01"),
    (Decimal("1.1"), "1.10"),
], ids=["half-up", "half-cent", "below-half", "string-int", "int", "carry", "negative", "decimal"])
def test_to_money_rounds_half_up(value, expected):
    assert to_money(value) == Decimal(expected)
    assert str(to_money(value)) == expected


def test_a_float_is_refused():
    with pytest.raises(TypeError, match="not a float"):
        to_money(19.99)


@pytest.mark.parametrize("bad", ["abc", "", "1,50", None, "1.2.3"])
def test_nonsense_is_refused(bad):
    with pytest.raises(ValueError, match="not an amount of money"):
        to_money(bad)


@pytest.mark.parametrize("amount, text", [
    ("0", "$0.00"), ("5", "$5.00"), ("1234.5", "$1,234.50"), ("1000000", "$1,000,000.00"),
])
def test_fmt(amount, text):
    assert fmt(to_money(amount)) == text
