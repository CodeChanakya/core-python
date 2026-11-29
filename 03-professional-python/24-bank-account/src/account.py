"""A bank account that protects its own rules."""


class InsufficientFundsError(Exception):
    """Raised when a withdrawal would take the account below its minimum balance."""

    def __init__(self, needed, available):
        super().__init__(f"cannot withdraw {needed:.2f}: only {available:.2f} available")
        self.needed = needed              # extra data, so callers can react to the error
        self.available = available


class BankAccount:
    """One account. The class is the blueprint; each object made from it is one real account."""

    bank_name = "CodeChanakya Bank"       # a CLASS attribute: one value shared by every account
    accounts_opened = 0

    def __init__(self, owner, balance=0, *, minimum=0):
        """Runs when you write BankAccount(...). `self` is the new account being set up."""
        if not owner.strip():
            raise ValueError("an account needs an owner")
        if balance < minimum:
            raise ValueError("the opening balance is below the minimum")
        self.owner = owner.strip()        # INSTANCE attributes: each account has its own
        self._balance = round(balance, 2) # the leading underscore means "please do not set this directly"
        self.minimum = minimum
        self._history = []                # a new list for every account
        BankAccount.accounts_opened += 1

    # ----- reading the balance, but not writing it directly -----
    @property
    def balance(self):
        """Read as account.balance (no brackets). There is no setter, so account.balance = 5 fails."""
        return self._balance

    @property
    def available(self):
        """How much can be withdrawn right now."""
        return round(self._balance - self.minimum, 2)

    # ----- actions -----
    @staticmethod
    def is_valid_amount(amount):
        """A staticmethod needs neither self nor cls: it is a plain helper that lives in the class."""
        return isinstance(amount, (int, float)) and amount > 0

    def deposit(self, amount):
        """Add money. Returns the new balance."""
        if not self.is_valid_amount(amount):
            raise ValueError("the amount must be more than zero")
        self._balance = round(self._balance + amount, 2)
        self._history.append(("deposit", amount, self._balance))
        return self._balance

    def withdraw(self, amount):
        """Take money out, but never below the minimum. Returns the new balance."""
        if not self.is_valid_amount(amount):
            raise ValueError("the amount must be more than zero")
        if amount > self.available:
            raise InsufficientFundsError(amount, self.available)
        self._balance = round(self._balance - amount, 2)
        self._history.append(("withdraw", amount, self._balance))
        return self._balance

    def transfer_to(self, other, amount):
        """Move money to another account. If the withdrawal fails, nothing is deposited."""
        self.withdraw(amount)             # may raise: then the next line never runs
        other.deposit(amount)

    def add_interest(self, percent):
        """Add interest as a percentage of the balance. Returns the interest added."""
        interest = round(self._balance * percent / 100, 2)
        if interest > 0:
            self.deposit(interest)
        return interest

    def statement(self):
        """A list of text lines: one per transaction, then the closing balance."""
        lines = [f"{kind:<9}{amount:>10.2f}{after:>12.2f}" for kind, amount, after in self._history]
        lines.append(f"{'balance':<9}{'':>10}{self._balance:>12.2f}")
        return lines

    def transaction_count(self):
        return len(self._history)

    # ----- how the object describes itself -----
    def __str__(self):
        """For people: what print(account) shows."""
        return f"{self.owner}: {self._balance:.2f}"

    def __repr__(self):
        """For programmers: unambiguous, and shown inside lists and in the console."""
        return f"BankAccount({self.owner!r}, {self._balance}, minimum={self.minimum})"

    def __eq__(self, other):
        """Two accounts are equal when owner and balance match."""
        if not isinstance(other, BankAccount):
            return NotImplemented
        return (self.owner, self._balance) == (other.owner, other._balance)

    __hash__ = None                        # mutable objects that compare by value must not be dict keys

    # ----- another way to make an account -----
    @classmethod
    def from_text(cls, text):
        """A classmethod gets the class itself as `cls`. Builds an account from 'Asha:500'."""
        owner, _, amount = text.partition(":")
        return cls(owner, float(amount or 0))
