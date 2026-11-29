class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

class Car(Vehicle):
    def __init__(self, brand, year, doors):
        self.doors = doors           # the parent's __init__ was never called

car = Car("Maruti", 2022, 4)
print("Doors:", car.doors)
print("Brand:", car.brand)
