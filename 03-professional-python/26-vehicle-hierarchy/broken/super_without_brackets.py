class Vehicle:
    def __init__(self, brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand, doors):
        super.__init__(brand)
        self.doors = doors

Car("Maruti", 4)
