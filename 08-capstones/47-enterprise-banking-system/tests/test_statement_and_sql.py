import pytest

from bank import Bank, connect


def test_a_statement(two):
    bank, first, second = two
    bank.deposit(first, 250)
    bank.transfer(first, second, 1_000)
    assert bank.statement(first).splitlines() == [
        "Statement for account 1, owner Asha",
        "  open              100.00      100.00",
        "  deposit             2.50      102.50",
        "  transfer_out      -10.00       92.50 (with 2)",
        "  balance: 92.50",
    ]


def test_history_is_a_list_of_frozen_entries(two):
    bank, first, _ = two
    entry = bank.history(first)[0]
    assert (entry.kind, entry.delta_cents, entry.balance_after, entry.counterpart_id) == ("open", 10_000, 10_000, None)
    with pytest.raises(AttributeError):
        entry.kind = "other"


@pytest.mark.parametrize("owner", ["O'Brien", 'say "hi"', "Robert'); DROP TABLE accounts;--", "x' OR '1'='1", "ünï–çødé 名前", "a" * 500])
def test_any_text_is_safe_as_an_owner_name(bank, owner):
    account = bank.open_account(owner)
    assert bank.owner(account) == owner.strip()
    assert bank.conn.execute("SELECT COUNT(*) FROM accounts").fetchone()[0] == 1


def test_a_note_cannot_inject_sql(two):
    bank, first, second = two
    bank.transfer(first, second, 100, note="x'); DELETE FROM ledger;--")
    assert len(bank.history(first)) == 2
    assert bank.history(first)[-1].note == "x'); DELETE FROM ledger;--"


def test_a_file_database_keeps_everything(tmp_path):
    path = tmp_path / "bank.db"
    conn = connect(path)
    bank = Bank(conn)
    first = bank.open_account("Asha", 1_000)
    second = bank.open_account("Ravi")
    bank.transfer(first, second, 400)
    conn.close()

    again = Bank(connect(path))
    assert (again.balance(first), again.balance(second)) == (600, 400)
    assert again.audit() == []
    assert len(again.history(second)) == 2
    again.conn.close()


def test_connecting_twice_does_not_wipe_the_data(tmp_path):
    path = tmp_path / "bank.db"
    first = connect(path)
    Bank(first).open_account("Asha", 5)
    first.close()
    second = connect(path)
    assert second.execute("SELECT COUNT(*) FROM accounts").fetchone()[0] == 1
    second.close()


def test_foreign_keys_are_switched_on():
    conn = connect()
    assert conn.execute("PRAGMA foreign_keys").fetchone()[0] == 1
    conn.close()
