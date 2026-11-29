from datetime import date

import pytest

from ledger import AccountName, Cents, ParseError, Transaction, load, parse_amount, parse_line


@pytest.mark.parametrize("text, cents", [
    ("12.50", 1250), ("12.5", 1250), ("12", 1200), ("0", 0), ("0.005", 1), ("0.004", 0),
    (" 7.99 ", 799), ("18.999", 1900), ("-3.10", -310), ("1234567.89", 123456789),
])
def test_parse_amount(text: str, cents: int) -> None:
    assert parse_amount(text) == cents


@pytest.mark.parametrize("text", ["ten", "", "1,50", "NaN", "Infinity", "1.2.3", "$5"])
def test_bad_amounts(text: str) -> None:
    with pytest.raises(ParseError, match="is not an amount"):
        parse_amount(text)


def test_parse_line() -> None:
    assert parse_line("2026-06-01, Salary, 2500.00, employer, bank") == Transaction(
        date(2026, 6, 1), "Salary", Cents(250000), AccountName("employer"), AccountName("bank"))


@pytest.mark.parametrize("line, message", [
    ("only,three,fields", "expected 5 fields, found 3"),
    ("", "expected 5 fields, found 1"),
    ("2026-06-01,a,1,b,c,d", "expected 5 fields, found 6"),
    ("2026-13-01, x, 5, a, b", "is not a date"),
    ("June 1, x, 5, a, b", "is not a date"),
    ("2026-06-01, x, five, a, b", "is not an amount"),
])
def test_bad_lines(line: str, message: str) -> None:
    with pytest.raises(ParseError, match=message):
        parse_line(line)


def test_load_keeps_good_lines_and_explains_bad_ones() -> None:
    lines = [
        "# header", "", "2026-06-01, A, 1, x, y", "nonsense", "   ",
        "2026-06-02, B, two, x, y", "2026-06-03, C, 3, y, x",
    ]
    good, problems = load(lines)
    assert [t.memo for t in good] == ["A", "C"]
    assert problems == ["line 4: expected 5 fields, found 1", "line 6: 'two' is not an amount"]


def test_load_accepts_any_iterable() -> None:
    good, problems = load(line for line in ["2026-06-01, A, 1, x, y"])
    assert len(good) == 1 and problems == []


def test_a_comment_may_be_indented() -> None:
    assert load(["   # a comment"]) == ([], [])
