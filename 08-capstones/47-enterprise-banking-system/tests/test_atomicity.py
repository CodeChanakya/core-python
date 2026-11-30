"""A transaction is all or nothing. These tests make the second half of an operation fail, and look at what is left."""
import sqlite3

import pytest

TRIGGER = ("CREATE TRIGGER explode BEFORE INSERT ON ledger WHEN NEW.note = 'explode' AND NEW.kind = '{kind}' "
           "BEGIN SELECT RAISE(ABORT, 'disk full'); END")


def snapshot(bank):
    accounts = [tuple(row) for row in bank.conn.execute("SELECT id, balance_cents, status FROM accounts ORDER BY id")]
    ledger = [tuple(row) for row in bank.conn.execute("SELECT * FROM ledger ORDER BY id")]
    return accounts, ledger


def test_a_transfer_that_fails_on_its_last_step_is_undone(two):
    bank, first, second = two
    bank.conn.execute(TRIGGER.format(kind="transfer_in"))
    before = snapshot(bank)
    with pytest.raises(sqlite3.DatabaseError, match="disk full"):
        bank.transfer(first, second, 4_000, note="explode")
    assert snapshot(bank) == before               # balances AND ledger: even the debit and its ledger line are gone
    assert bank.audit() == []


def test_a_transfer_that_fails_on_its_first_ledger_line_is_undone(two):
    bank, first, second = two
    bank.conn.execute(TRIGGER.format(kind="transfer_out"))
    before = snapshot(bank)
    with pytest.raises(sqlite3.DatabaseError):
        bank.transfer(first, second, 4_000, note="explode")
    assert snapshot(bank) == before


@pytest.mark.parametrize("operation, kind", [("deposit", "deposit"), ("withdraw", "withdraw"), ("charge_fee", "fee")])
def test_single_account_operations_are_undone_too(two, operation, kind):
    bank, first, _ = two
    bank.conn.execute(TRIGGER.format(kind=kind))
    before = snapshot(bank)
    with pytest.raises(sqlite3.DatabaseError):
        getattr(bank, operation)(first, 100, note="explode")
    assert snapshot(bank) == before


def test_opening_an_account_that_fails_leaves_no_account(bank):
    bank.conn.execute("CREATE TRIGGER no_open BEFORE INSERT ON ledger WHEN NEW.kind = 'open' BEGIN SELECT RAISE(ABORT, 'disk full'); END")
    with pytest.raises(sqlite3.DatabaseError, match="disk full"):
        bank.open_account("Asha", 500)
    assert bank.conn.execute("SELECT COUNT(*) FROM accounts").fetchone()[0] == 0


def test_after_a_failure_the_bank_keeps_working(two):
    bank, first, second = two
    bank.conn.execute(TRIGGER.format(kind="transfer_in"))
    with pytest.raises(sqlite3.DatabaseError):
        bank.transfer(first, second, 4_000, note="explode")
    assert bank.transfer(first, second, 4_000, note="fine") == (6_000, 4_000)
    assert bank.audit() == []


def test_the_database_itself_refuses_a_negative_balance(two):
    bank, first, _ = two
    with pytest.raises(sqlite3.IntegrityError, match="CHECK"):
        bank.conn.execute("UPDATE accounts SET balance_cents = -1 WHERE id = ?", (first,))


def test_the_database_refuses_a_ledger_line_for_a_missing_account(bank):
    with pytest.raises(sqlite3.IntegrityError, match="FOREIGN KEY"):
        bank.conn.execute("INSERT INTO ledger (account_id, kind, delta_cents, balance_after) VALUES (42, 'deposit', 1, 1)")


def test_the_database_refuses_an_unknown_status(two):
    bank, first, _ = two
    with pytest.raises(sqlite3.IntegrityError):
        bank.conn.execute("UPDATE accounts SET status = 'frozen' WHERE id = ?", (first,))
