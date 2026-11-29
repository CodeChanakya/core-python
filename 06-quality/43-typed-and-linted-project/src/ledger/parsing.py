"""Turning text into typed values."""
from collections.abc import Iterable
from datetime import date
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from .model import Transaction
from .types import AccountName, Cents, Row


class ParseError(ValueError):
    """A line of input could not be understood."""


def parse_amount(text: str) -> Cents:
    """'12.50' -> 1250 cents. Rounds half-up to whole cents."""
    try:
        cents = (Decimal(text.strip()) * 100).to_integral_value(rounding=ROUND_HALF_UP)
        return Cents(int(cents))
    except (InvalidOperation, ValueError, OverflowError):      # 'ten', 'NaN' and 'Infinity' all end up here
        raise ParseError(f"{text.strip()!r} is not an amount") from None


def row_to_transaction(row: Row) -> Transaction:
    try:
        day = date.fromisoformat(row["day"])
    except ValueError:
        raise ParseError(f"{row['day']!r} is not a date like 2026-06-15") from None
    amount = parse_amount(row["amount"])
    return Transaction(day, row["memo"], amount, AccountName(row["source"]), AccountName(row["target"]))


def parse_line(line: str) -> Transaction:
    parts = [part.strip() for part in line.split(",")]
    if len(parts) != 5:
        raise ParseError(f"expected 5 fields, found {len(parts)}")
    day, memo, amount, source, target = parts
    return row_to_transaction({"day": day, "memo": memo, "amount": amount, "source": source, "target": target})


def load(lines: Iterable[str]) -> tuple[list[Transaction], list[str]]:
    """Every good line as a Transaction, and a message for every bad one. Blank and # lines are skipped."""
    good: list[Transaction] = []
    problems: list[str] = []
    for number, line in enumerate(lines, start=1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        try:
            good.append(parse_line(line))
        except ParseError as error:
            problems.append(f"line {number}: {error}")
    return good, problems
