"""Worked answers to exercises 2, 3 and 5. They add new payment methods and helpers."""
from payments import PaymentError, PaymentMethod


class NetBanking(PaymentMethod):
    """Exercise 2: a method with a flat fee of 10, and a balance."""

    def __init__(self, bank, balance):
        self.bank = bank
        self.balance = balance

    @property
    def name(self):
        return f"net banking {self.bank}"

    def fee(self, amount):
        return 10

    def charge(self, total):
        if total > self.balance:
            raise PaymentError(f"{self.name} has too little balance")
        self.balance -= total


class GiftCard(PaymentMethod):
    """Exercise 3: can be used for part of a bill and then has less left. Never has a fee."""

    def __init__(self, value):
        self.value = value

    @property
    def name(self):
        return "gift card"

    def charge(self, total):
        if total > self.value:
            raise PaymentError("the gift card does not cover this")
        self.value -= total


def cheapest_method(methods, amount):
    """Exercise 5: the method with the lowest fee for `amount`. The first wins a tie. None for an empty list."""
    best = None
    for method in methods:
        if best is None or method.fee(amount) < best.fee(amount):
            best = method
    return best
