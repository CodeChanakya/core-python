class Vehicle:
    def rental_cost(self, days):
        return 1000 * days

class Truck(Vehicle):
    def rental_cost(self, days, tons):      # one parameter more than the parent's method
        return 1000 * days + 100 * tons

fleet = [Vehicle(), Truck()]
for vehicle in fleet:
    print(vehicle.rental_cost(3))
