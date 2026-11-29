from datetime import date

import pytest

from ledger import AccountName, Cents, Ledger, Transaction

BANK, SHOP, PAY = AccountName("bank"), AccountName("shop"), AccountName("employer")


def entry(day: int, memo: str, amount: int, source: AccountName = BANK, target: AccountName = SHOP) -> Transaction:
    return Transaction(date(2026, 6, day), memo, Cents(amount), source, target)


@pytest.fixture
def ledger() -> Ledger:
    ledger = Ledger()
    ledger.post(entry(1, "Salary", 250000, PAY, BANK))
    ledger.post(entry(3, "Groceries", 8435))
    ledger.post(entry(2, "Coffee", 1250))
    return ledger


def test_a_new_ledger_is_empty() -> None:
    assert Ledger().entries == ()
    assert Ledger().balances() == {}
    assert Ledger().balance(BANK) == 0


def test_entries_are_oldest_first(ledger: Ledger) -> None:
    assert [e.memo for e in ledger.entries] == ["Salary", "Coffee", "Groceries"]


def test_entries_cannot_be_used_to_change_the_ledger(ledger: Ledger) -> None:
    assert isinstance(ledger.entries, tuple)
    assert len(ledger.entries) == 3


def test_balances_add_up(ledger: Ledger) -> None:
    assert ledger.balances() == {BANK: 250000 - 8435 - 1250, PAY: -250000, SHOP: 8435 + 1250}
    assert sum(ledger.balances().values()) == 0                     # money only moves, it is never made


def test_balance_of_an_unknown_account(ledger: Ledger) -> None:
    assert ledger.balance(AccountName("nobody")) == 0


@pytest.mark.parametrize("amount", [0, -1, -500])
def test_amounts_must_be_positive(amount: int) -> None:
    with pytest.raises(ValueError, match="positive"):
        Ledger().post(entry(1, "x", amount))


def test_source_and_target_must_differ() -> None:
    with pytest.raises(ValueError, match="differ"):
        Ledger().post(entry(1, "x", 100, BANK, BANK))


def test_a_refused_post_changes_nothing(ledger: Ledger) -> None:
    with pytest.raises(ValueError):
        ledger.post(entry(9, "bad", 0))
    assert len(ledger.entries) == 3


def test_find_is_case_insensitive_and_returns_the_oldest(ledger: Ledger) -> None:
    ledger.post(entry(10, "More coffee", 300))
    found = ledger.find("COFFEE")
    assert found is not None and found.memo == "Coffee"


def test_find_returns_none_when_nothing_matches(ledger: Ledger) -> None:
    assert ledger.find("yacht") is None


def test_largest(ledger: Ledger) -> None:
    assert [e.memo for e in ledger.largest(2)] == ["Salary", "Groceries"]
    assert ledger.largest(0) == []
    assert ledger.largest(-3) == []
    assert len(ledger.largest(99)) == 3


def test_ties_in_largest_are_broken_by_date_then_memo() -> None:
    ledger = Ledger()
    ledger.post(entry(5, "B", 100))
    ledger.post(entry(5, "A", 100))
    ledger.post(entry(4, "Z", 100))
    assert [e.memo for e in ledger.largest(3)] == ["Z", "A", "B"]


def test_transactions_are_frozen() -> None:
    with pytest.raises(AttributeError):
        entry(1, "x", 5).memo = "changed"  # type: ignore[misc]
