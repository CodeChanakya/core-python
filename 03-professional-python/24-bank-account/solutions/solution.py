"""Worked answers to exercises 2, 4 and 5."""
from account import BankAccount, InsufficientFundsError


class SavingsAccount(BankAccount):
    """Exercise 2: an account that allows only `limit` withdrawals per month (a first taste of inheritance)."""

    def __init__(self, owner, balance=0, *, limit=2):
        super().__init__(owner, balance)
        self.limit = limit
        self._withdrawals = 0

    def withdraw(self, amount):
        if self._withdrawals >= self.limit:
            raise InsufficientFundsError(amount, 0)
        result = super().withdraw(amount)
        self._withdrawals += 1
        return result


def total_balance(accounts):
    """Exercise 4: the sum of the balances of any number of accounts."""
    return round(sum(account.balance for account in accounts), 2)


def richest(accounts):
    """Exercise 5: the account with the highest balance, or None for an empty list. The first one wins a tie."""
    best = None
    for account in accounts:
        if best is None or account.balance > best.balance:
            best = account
    return best
