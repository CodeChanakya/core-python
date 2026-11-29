from dataclasses import dataclass
from datetime import date

import pytest

from ledger import AccountName, Cents, Ledger, Transaction, format_cents, statement
from ledger.generic import first, group_by, total_amount


@pytest.mark.parametrize("cents, plain, accounting", [
    (0, "$0.00", "$0.00"), (5, "$0.05", "$0.05"), (123456, "$1,234.56", "$1,234.56"),
    (-1200, "-$12.00", "($12.00)"), (-5, "-$0.05", "($0.05)"), (100000000, "$1,000,000.00", "$1,000,000.00"),
])
def test_format_cents(cents: int, plain: str, accounting: str) -> None:
    assert format_cents(Cents(cents)) == plain
    assert format_cents(Cents(cents), "accounting") == accounting


def test_the_statement() -> None:
    ledger = Ledger()
    employer, bank, landlord = AccountName("employer"), AccountName("bank"), AccountName("landlord")
    ledger.post(Transaction(date(2026, 6, 1), "Salary", Cents(250000), employer, bank))
    ledger.post(Transaction(date(2026, 6, 2), "Rent", Cents(90000), bank, landlord))
    assert statement(ledger).splitlines() == [
        "2026-06-01  Salary        $2,500.00  employer -> bank",
        "2026-06-02  Rent            $900.00  bank -> landlord",
        "",
        "bank         $1,600.00",
        "employer   ($2,500.00)",
        "landlord       $900.00",
    ]


def test_an_empty_statement() -> None:
    assert statement(Ledger()) == ""


def test_first() -> None:
    assert first([3, 4]) == 3
    assert first("hello") == "h"
    assert first([]) is None
    assert first(()) is None


def test_group_by_keeps_every_item_in_order() -> None:
    groups = group_by(["apple", "avocado", "banana", "blueberry", "cherry"], lambda word: word[0])
    assert groups == {"a": ["apple", "avocado"], "b": ["banana", "blueberry"], "c": ["cherry"]}
    assert group_by([], len) == {}


def test_group_by_with_a_tuple_key() -> None:
    groups = group_by([1, 2, 3, 4], lambda n: (n % 2 == 0, n > 2))
    assert groups == {(False, False): [1], (True, False): [2], (False, True): [3], (True, True): [4]}


@dataclass
class Receipt:
    """Not a Transaction, and does not inherit from anything: it still fits HasAmount."""

    amount: Cents


def test_total_amount_accepts_anything_with_an_amount() -> None:
    assert total_amount([Receipt(Cents(100)), Receipt(Cents(250))]) == 350
    assert total_amount([]) == 0
    entries = [Transaction(date(2026, 6, 1), "x", Cents(5), AccountName("a"), AccountName("b"))]
    assert total_amount(entries) == 5
