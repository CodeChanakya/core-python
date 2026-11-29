from abc import abstractmethod

class PaymentMethod:                 # ABC is missing from the brackets
    @abstractmethod
    def charge(self, total):
        ...

method = PaymentMethod()
print("Created with no complaint:", method)
print("charge() gives back:", method.charge(100))
