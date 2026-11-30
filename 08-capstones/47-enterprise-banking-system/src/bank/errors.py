"""Every error the bank raises on purpose is a BankError, so a caller can catch them all at once."""


class BankError(Exception):
    """Base class of every bank error."""


class InvalidAmount(BankError):
    """An amount that is not a whole, positive number of cents (or not a valid money text)."""


class AccountNotFound(BankError):
    def __init__(self, account_id):
        super().__init__(f"account {account_id} does not exist")
        self.account_id = account_id


class AccountClosed(BankError):
    def __init__(self, account_id):
        super().__init__(f"account {account_id} is closed")
        self.account_id = account_id


class InsufficientFunds(BankError):
    def __init__(self, account_id, balance, wanted):
        super().__init__(f"account {account_id} has {balance} cents, {wanted} wanted")
        self.account_id, self.balance, self.wanted = account_id, balance, wanted


class SameAccount(BankError):
    """A transfer from an account to itself."""
