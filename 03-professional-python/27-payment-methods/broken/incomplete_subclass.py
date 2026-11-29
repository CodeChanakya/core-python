from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def charge(self, total):
        ...

    @abstractmethod
    def refund(self, total):
        ...

class Wallet(PaymentMethod):
    def charge(self, total):
        print("Charged", total)

wallet = Wallet()
