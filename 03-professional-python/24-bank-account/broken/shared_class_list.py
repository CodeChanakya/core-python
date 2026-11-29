class Account:
    history = []                       # defined on the class, so every account shares it

    def __init__(self, owner):
        self.owner = owner

    def deposit(self, amount):
        self.history.append(amount)

asha = Account("Asha")
bilal = Account("Bilal")
asha.deposit(500)
print("Asha's history :", asha.history)
print("Bilal's history:", bilal.history)
