"""Payment methods behind one interface."""
from abc import ABC, abstractmethod
from collections import namedtuple

Receipt = namedtuple("Receipt", ["method", "amount", "fee", "total"])


class PaymentError(Exception):
    """The payment could not be made."""


class PaymentMethod(ABC):
    """The contract. You cannot create a PaymentMethod directly: it only describes what the others must do."""

    @property
    @abstractmethod
    def name(self):
        """A short name for receipts. Every subclass must supply one."""

    @abstractmethod
    def charge(self, total):
        """Take `total` rupees or raise PaymentError. Every subclass must supply this."""

    # ----- shared behaviour, written once -----
    def fee(self, amount):
        """The extra charge for using this method. The default is none; subclasses may override it."""
        return 0

    def validate(self, amount):
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise PaymentError("the amount must be a whole number of rupees")
        if amount <= 0:
            raise PaymentError("the amount must be more than zero")

    def process(self, amount):
        """The TEMPLATE METHOD: the steps are fixed here, and the subclasses fill in fee() and charge()."""
        self.validate(amount)
        fee = self.fee(amount)
        total = amount + fee
        self.charge(total)                  # the one step that differs most
        return Receipt(self.name, amount, fee, total)

    def __str__(self):
        return self.name


class CreditCard(PaymentMethod):
    """Stores only the last four digits and a limit. A real full card number must never be stored."""

    def __init__(self, last4, limit):
        if not (isinstance(last4, str) and len(last4) == 4 and last4.isdigit()):
            raise ValueError("last4 must be exactly four digits")
        self.last4 = last4
        self.limit = limit
        self.spent = 0

    @property
    def name(self):
        return f"card ending {self.last4}"

    def fee(self, amount):
        return amount * 2 // 100            # 2%, rounded down

    def charge(self, total):
        if self.spent + total > self.limit:
            raise PaymentError(f"{self.name} would go over its limit")
        self.spent += total


class UPI(PaymentMethod):
    def __init__(self, upi_id, balance):
        name, at, bank = upi_id.partition("@")
        if not (name and at and bank):
            raise ValueError("a UPI id looks like name@bank")
        self.upi_id = upi_id
        self.balance = balance

    @property
    def name(self):
        return f"UPI {self.upi_id}"

    def charge(self, total):
        if total > self.balance:
            raise PaymentError(f"{self.name} has too little balance")
        self.balance -= total


class Wallet(PaymentMethod):
    def __init__(self, balance=0):
        self.balance = balance

    @property
    def name(self):
        return "wallet"

    def charge(self, total):
        if total > self.balance:
            raise PaymentError("the wallet has too little balance")
        self.balance -= total


class CashOnDelivery(PaymentMethod):
    """No money moves now, so charge() has nothing to refuse. There is a flat handling fee of 40."""

    @property
    def name(self):
        return "cash on delivery"

    def fee(self, amount):
        return 40

    def charge(self, total):
        pass                                # the money is collected at the door


class Voucher:
    """NOT a PaymentMethod. It has the right methods anyway, and the checkout accepts it.
    This is DUCK TYPING: if it walks like a duck and quacks like a duck, it is treated as a duck."""

    def __init__(self, code, value):
        self.code = code
        self.value = value

    def process(self, amount):
        if amount > self.value:
            raise PaymentError(f"voucher {self.code} covers only {self.value}")
        self.value -= amount
        return Receipt(f"voucher {self.code}", amount, 0, amount)


def pay_first_that_works(methods, amount):
    """Try each method in order. Returns (receipt, list of failure messages).
    The loop never asks what KIND of method it has: every one answers process()."""
    failures = []
    for method in methods:
        try:
            return method.process(amount), failures
        except PaymentError as error:
            failures.append(f"{method}: {error}")
    raise PaymentError("; ".join(failures) or "no payment methods given")


def total_fees(methods, amount):
    """What each method would charge in fees for `amount`, as {name: fee}. Nothing is charged."""
    return {str(method): method.fee(amount) for method in methods}
