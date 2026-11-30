import random

import pytest

from bank import BankError


def test_a_new_bank_balances(bank):
    assert bank.audit() == []


def test_a_busy_bank_balances(two):
    bank, first, second = two
    bank.deposit(second, 500)
    bank.transfer(first, second, 2_000)
    bank.withdraw(second, 300)
    bank.charge_fee(first, 100)
    bank.transfer(second, first, 50)
    assert bank.audit() == []
    assert bank.total_held() == 10_000 + 500 - 300 - 100


def test_the_audit_notices_a_balance_edited_by_hand(two):
    bank, first, _ = two
    bank.conn.execute("UPDATE accounts SET balance_cents = balance_cents + 1 WHERE id = ?", (first,))
    problems = bank.audit()
    assert any("account 1" in problem and "ledger adds up to 10000" in problem for problem in problems)
    assert any("last ledger line" in problem for problem in problems)


def test_the_audit_notices_a_deleted_ledger_line(two):
    bank, first, second = two
    bank.transfer(first, second, 1_000)
    bank.conn.execute("DELETE FROM ledger WHERE kind = 'transfer_in'")
    problems = bank.audit()
    assert any("do not cancel out" in problem for problem in problems)
    assert any("account 2" in problem for problem in problems)


def test_the_audit_notices_an_account_with_no_ledger(bank):
    bank.conn.execute("INSERT INTO accounts (owner) VALUES ('ghost')")
    assert bank.audit() == ["account 1: has no ledger lines"]


@pytest.mark.parametrize("seed", [1, 2, 3, 4, 5, 6])
def test_random_operations_never_break_the_books(bank, seed):
    rng = random.Random(seed)
    ids = [bank.open_account(f"owner{i}", rng.randrange(0, 5_000)) for i in range(5)]
    expected_total = bank.total_held()
    for _ in range(300):
        action = rng.choice(["deposit", "withdraw", "transfer", "transfer", "fee"])
        account, other = rng.sample(ids, 2)
        cents = rng.randrange(1, 3_000)
        try:
            if action == "deposit":
                bank.deposit(account, cents)
                expected_total += cents
            elif action == "withdraw":
                bank.withdraw(account, cents)
                expected_total -= cents
            elif action == "fee":
                bank.charge_fee(account, cents)
                expected_total -= cents
            else:
                bank.transfer(account, other, cents)
        except BankError:
            pass                                  # refused operations must leave no trace
        assert bank.total_held() == expected_total
    assert bank.audit() == []
    assert all(bank.balance(account) >= 0 for account in ids)


def test_the_history_replays_to_the_balance(two):
    bank, first, second = two
    bank.deposit(first, 700)
    bank.transfer(first, second, 1_234)
    bank.withdraw(first, 66)
    entries = bank.history(first)
    assert sum(entry.delta_cents for entry in entries) == bank.balance(first)
    assert [entry.balance_after for entry in entries] == [10_000, 10_700, 9_466, 9_400]
