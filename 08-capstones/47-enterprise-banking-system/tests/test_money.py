import pytest

from bank import InvalidAmount, format_cents, parse_amount
from bank.money import check_cents


@pytest.mark.parametrize("text, cents", [
    ("12.50", 1250), ("7", 700), ("0.05", 5), ("0.5", 50), (" 3.10 ", 310), ("1,234.50", 123450),
    ("1000000", 100_000_000), ("12.", 1200), (".25", 25), ("0.10", 10), ("19.99", 1999), ("1e2", 10000),
])
def test_parse_amount(text, cents):
    assert parse_amount(text) == cents


@pytest.mark.parametrize("text", ["0", "0.00", "-1", "-0.01", "abc", "", "  ", "12.345", "1.001", "NaN", "inf", "-inf",
                                  "1e30", "12 50", "$5", "1..2"])
def test_parse_amount_refuses(text):
    with pytest.raises(InvalidAmount):
        parse_amount(text)


@pytest.mark.parametrize("value", [12.5, None, 5, ["1"], b"1"])
def test_parse_amount_needs_text(value):
    with pytest.raises(InvalidAmount, match="text"):
        parse_amount(value)


def test_float_trap_is_avoided():
    assert 0.1 + 0.2 != 0.3                       # why the bank does not use floats
    assert parse_amount("0.1") + parse_amount("0.2") == parse_amount("0.3") == 30


@pytest.mark.parametrize("cents, text", [(0, "0.00"), (5, "0.05"), (1250, "12.50"), (100, "1.00"), (123456789, "1,234,567.89"),
                                         (-5, "-0.05"), (-123456, "-1,234.56")])
def test_format_cents(cents, text):
    assert format_cents(cents) == text


@pytest.mark.parametrize("cents", [1, 50, 99, 100, 123456, 999_999_999])
def test_format_then_parse_round_trip(cents):
    assert parse_amount(format_cents(cents)) == cents


@pytest.mark.parametrize("bad", [0, -5, 1.5, "5", None, True, False, 10**13])
def test_check_cents_refuses(bad):
    with pytest.raises(InvalidAmount):
        check_cents(bad)


def test_check_cents_returns_a_good_value():
    assert check_cents(250) == 250
