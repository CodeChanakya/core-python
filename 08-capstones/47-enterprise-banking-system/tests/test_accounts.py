import pytest

from bank import AccountClosed, AccountNotFound, BankError, InsufficientFunds, InvalidAmount, SameAccount


def test_open_account_with_and_without_money(bank):
    assert bank.open_account("Asha", 500) == 1
    assert bank.open_account("Ravi") == 2
    assert bank.balance(1) == 500 and bank.balance(2) == 0
    assert bank.owner(1) == "Asha" and bank.is_open(2)


def test_the_owner_name_is_trimmed(bank):
    assert bank.owner(bank.open_account("  Asha  ")) == "Asha"


@pytest.mark.parametrize("owner", ["", "   ", None, 5])
def test_an_account_needs_an_owner(bank, owner):
    with pytest.raises(BankError, match="owner"):
        bank.open_account(owner)
    assert bank.total_held() == 0


@pytest.mark.parametrize("opening", [-1, 1.5, "10"])
def test_bad_opening_balance(bank, opening):
    with pytest.raises(InvalidAmount):
        bank.open_account("Asha", opening)
    assert bank.conn.execute("SELECT COUNT(*) FROM accounts").fetchone()[0] == 0


def test_deposit(two):
    bank, first, _ = two
    assert bank.deposit(first, 250) == 10_250
    assert bank.balance(first) == 10_250


def test_withdraw(two):
    bank, first, _ = two
    assert bank.withdraw(first, 2_500) == 7_500


def test_withdraw_everything_is_allowed(two):
    bank, first, _ = two
    assert bank.withdraw(first, 10_000) == 0


def test_overdraft_is_refused_and_changes_nothing(two):
    bank, first, _ = two
    with pytest.raises(InsufficientFunds) as caught:
        bank.withdraw(first, 10_001)
    assert caught.value.balance == 10_000 and caught.value.wanted == 10_001
    assert bank.balance(first) == 10_000
    assert len(bank.history(first)) == 1


@pytest.mark.parametrize("method", ["deposit", "withdraw", "charge_fee"])
@pytest.mark.parametrize("cents", [0, -1, 2.5, "5", None, True])
def test_bad_amounts_are_refused(two, method, cents):
    bank, first, _ = two
    with pytest.raises(InvalidAmount):
        getattr(bank, method)(first, cents)
    assert bank.balance(first) == 10_000


@pytest.mark.parametrize("method", ["deposit", "withdraw", "charge_fee", "balance", "history", "close_account"])
def test_unknown_account(bank, method):
    args = (99,) if method in {"balance", "history", "close_account"} else (99, 10)
    with pytest.raises(AccountNotFound, match="99"):
        getattr(bank, method)(*args)


def test_charge_fee_is_recorded_as_a_fee(two):
    bank, first, _ = two
    assert bank.charge_fee(first, 300) == 9_700
    assert bank.history(first)[-1].kind == "fee"
    with pytest.raises(InsufficientFunds):
        bank.charge_fee(first, 10_000)


def test_transfer(two):
    bank, first, second = two
    assert bank.transfer(first, second, 4_000, note="rent") == (6_000, 4_000)
    assert bank.balance(first) == 6_000 and bank.balance(second) == 4_000
    assert bank.total_held() == 10_000


def test_transfer_writes_both_sides_of_the_ledger(two):
    bank, first, second = two
    bank.transfer(first, second, 1_000, note="x")
    out, incoming = bank.history(first)[-1], bank.history(second)[-1]
    assert (out.kind, out.delta_cents, out.counterpart_id, out.note) == ("transfer_out", -1_000, second, "x")
    assert (incoming.kind, incoming.delta_cents, incoming.counterpart_id) == ("transfer_in", 1_000, first)


def test_transfer_of_the_whole_balance(two):
    bank, first, second = two
    bank.transfer(first, second, 10_000)
    assert bank.balance(first) == 0


def test_transfer_to_yourself(two):
    bank, first, _ = two
    with pytest.raises(SameAccount):
        bank.transfer(first, first, 100)


def test_transfer_over_the_balance(two):
    bank, first, second = two
    with pytest.raises(InsufficientFunds):
        bank.transfer(first, second, 10_001)
    assert (bank.balance(first), bank.balance(second)) == (10_000, 0)


@pytest.mark.parametrize("source, target", [(1, 99), (99, 1), (98, 99)])
def test_transfer_with_a_missing_account(two, source, target):
    bank, _, _ = two
    with pytest.raises(AccountNotFound):
        bank.transfer(source, target, 100)
    assert bank.balance(1) == 10_000 and bank.total_held() == 10_000


def test_closing_needs_a_zero_balance(two):
    bank, first, _ = two
    with pytest.raises(BankError, match="still holds 100.00"):
        bank.close_account(first)
    assert bank.is_open(first)


def test_a_closed_account_takes_part_in_nothing(two):
    bank, first, second = two
    bank.close_account(second)
    assert not bank.is_open(second)
    for action in (lambda: bank.deposit(second, 1), lambda: bank.withdraw(second, 1),
                   lambda: bank.transfer(first, second, 1), lambda: bank.transfer(second, first, 1),
                   lambda: bank.close_account(second)):
        with pytest.raises(AccountClosed):
            action()
    assert bank.history(second)[-1].kind == "close"
    assert bank.balance(first) == 10_000


def test_a_closed_account_can_still_be_read(two):
    bank, _, second = two
    bank.close_account(second)
    assert bank.balance(second) == 0 and len(bank.history(second)) == 2


def test_all_bank_errors_share_one_base():
    for error in (AccountNotFound, AccountClosed, InsufficientFunds, InvalidAmount, SameAccount):
        assert issubclass(error, BankError)
