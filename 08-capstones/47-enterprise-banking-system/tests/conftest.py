import pytest

from bank import Bank, connect


@pytest.fixture
def bank():
    """A fresh bank in memory for each test."""
    conn = connect()
    yield Bank(conn)
    conn.close()


@pytest.fixture
def two(bank):
    """A bank with account 1 (100.00) and account 2 (empty)."""
    first = bank.open_account("Asha", 10_000)
    second = bank.open_account("Ravi")
    return bank, first, second
