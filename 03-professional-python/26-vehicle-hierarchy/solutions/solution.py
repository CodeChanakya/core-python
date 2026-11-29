"""Worked answers to exercises 2, 4 and 5. They add new children to the family."""
from vehicles import Car, Vehicle


class Bicycle(Vehicle):
    """Exercise 2: a vehicle with two wheels and a small daily rate. Adds a `gears` attribute."""

    kind = "bicycle"
    wheels = 2
    daily_rate = 150

    def __init__(self, brand, model, year, gears=1):
        super().__init__(brand, model, year)
        self.gears = gears

    def describe(self):
        return super().describe() + f", {self.gears} gears"


class LuxuryCar(Car):
    """Exercise 4: a Car that charges 50% more, and keeps the weekly discount."""

    kind = "luxury car"

    def rental_cost(self, days):
        return super().rental_cost(days) * 3 // 2


def oldest(vehicles, current_year):
    """Exercise 5: the oldest vehicle, or None when the list is empty. The first wins a tie."""
    best = None
    for vehicle in vehicles:
        if best is None or vehicle.age(current_year) > best.age(current_year):
            best = vehicle
    return best
