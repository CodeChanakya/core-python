import sqlite3

import pytest

from solution import parse_amount, top_balances, transfer_all_or_nothing


@pytest.fixture
def conn():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, owner TEXT, balance_cents INTEGER NOT NULL CHECK (balance_cents >= 0))")
    connection.executemany("INSERT INTO accounts (owner, balance_cents) VALUES (?, ?)",
                           [("Asha", 500), ("Ravi", 900), ("Meera", 900), ("Dev", 0)])
    connection.commit()
    return connection


@pytest.mark.parametrize("text, cents", [("12.50", 1250), ("7", 700), (" 0.05 ", 5)])
def test_parse_amount(text, cents):
    assert parse_amount(text) == cents


@pytest.mark.parametrize("text", ["0", "-1", "abc", "1.234", "NaN", None])
def test_parse_amount_refuses(text):
    with pytest.raises(ValueError):
        parse_amount(text)


def test_top_balances_orders_and_breaks_ties_by_id(conn):
    assert top_balances(conn, 3) == [(2, "Ravi", 900), (3, "Meera", 900), (1, "Asha", 500)]
    assert top_balances(conn, 0) == []
    assert len(top_balances(conn, 99)) == 4


def test_top_balances_refuses_text_as_a_count(conn):
    with pytest.raises(TypeError):
        top_balances(conn, "2 OR 1=1")


def test_all_or_nothing_applies_every_move(conn):
    transfer_all_or_nothing(conn, [(1, 4, 200), (2, 4, 300)])
    assert [row[0] for row in conn.execute("SELECT balance_cents FROM accounts ORDER BY id")] == [300, 600, 900, 500]


def test_all_or_nothing_undoes_the_early_moves_when_a_late_one_fails(conn):
    with pytest.raises(ValueError, match="cannot pay"):
        transfer_all_or_nothing(conn, [(1, 4, 200), (2, 4, 300), (4, 1, 10_000)])
    assert [row[0] for row in conn.execute("SELECT balance_cents FROM accounts ORDER BY id")] == [500, 900, 900, 0]


def test_all_or_nothing_with_a_missing_target(conn):
    with pytest.raises(ValueError, match="does not exist"):
        transfer_all_or_nothing(conn, [(1, 4, 100), (1, 99, 100)])
    assert conn.execute("SELECT balance_cents FROM accounts WHERE id = 1").fetchone()[0] == 500
