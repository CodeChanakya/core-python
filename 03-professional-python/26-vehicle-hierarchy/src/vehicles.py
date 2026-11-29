"""A rental company's vehicles, built with inheritance."""


class Vehicle:
    """The parent. Everything a vehicle has in common lives here."""

    kind = "vehicle"          # class attributes: children replace them with their own values
    wheels = 4
    daily_rate = 1000         # rupees per day

    def __init__(self, brand, model, year):
        if year < 1886:
            raise ValueError("there were no vehicles before 1886")
        self.brand = brand
        self.model = model
        self.year = year

    def age(self, current_year):
        """Years since it was made."""
        return current_year - self.year

    def rental_cost(self, days):
        """The base price: rate times days. Children override this when their pricing differs."""
        if days < 1:
            raise ValueError("rent for at least one day")
        return self.daily_rate * days

    def describe(self):
        """One line about the vehicle. Uses self.kind, so each child shows its own kind."""
        return f"{self.year} {self.brand} {self.model} ({self.kind}, {self.wheels} wheels)"

    def __str__(self):
        return self.describe()


class Car(Vehicle):
    """A Car IS A Vehicle. It inherits __init__, age, describe and __str__ without writing them again."""

    kind = "car"
    daily_rate = 2000

    def __init__(self, brand, model, year, doors=4):
        super().__init__(brand, model, year)      # let the parent set up brand, model and year
        self.doors = doors                        # then add what only cars have

    def rental_cost(self, days):
        """OVERRIDE: the same name, different rule. A week or more earns 10% off."""
        total = super().rental_cost(days)         # reuse the parent's checking and base price
        if days >= 7:
            total = total * 90 // 100
        return total

    def describe(self):
        """EXTEND: start with the parent's text and add to it."""
        return super().describe() + f", {self.doors} doors"


class Motorcycle(Vehicle):
    kind = "motorcycle"
    wheels = 2
    daily_rate = 800

    def __init__(self, brand, model, year, sidecar=False):
        super().__init__(brand, model, year)
        self.sidecar = sidecar

    def rental_cost(self, days):
        """A sidecar adds 200 rupees a day."""
        extra = 200 * days if self.sidecar else 0
        return super().rental_cost(days) + extra


class Truck(Vehicle):
    kind = "truck"
    wheels = 6
    daily_rate = 5000

    def __init__(self, brand, model, year, capacity_tons):
        super().__init__(brand, model, year)
        if capacity_tons <= 0:
            raise ValueError("a truck must carry something")
        self.capacity_tons = capacity_tons

    def rental_cost(self, days):
        """Heavier trucks cost more: 100 rupees per ton per day on top of the base."""
        return super().rental_cost(days) + 100 * self.capacity_tons * days


class ElectricCar(Car):
    """A child of a child. It inherits from Car, which inherits from Vehicle."""

    kind = "electric car"
    daily_rate = 2500

    def __init__(self, brand, model, year, battery_kwh, doors=4):
        super().__init__(brand, model, year, doors)    # Car.__init__ will call Vehicle.__init__
        self.battery_kwh = battery_kwh

    def rental_cost(self, days):
        """Charging is included: 150 rupees a day on top of the Car price (and its weekly discount)."""
        return super().rental_cost(days) + 150 * days

    def describe(self):
        return super().describe() + f", {self.battery_kwh} kWh"


# ----- functions that work on ANY vehicle, whatever its class -----

def describe_all(vehicles):
    """One line each. Each object answers describe() in its own way."""
    return [vehicle.describe() for vehicle in vehicles]


def total_rental(vehicles, days):
    """The cost of renting every vehicle for the same number of days."""
    return sum(vehicle.rental_cost(days) for vehicle in vehicles)


def count_by_kind(vehicles):
    """{kind: how many}, sorted by kind."""
    counts = {}
    for vehicle in vehicles:
        counts[vehicle.kind] = counts.get(vehicle.kind, 0) + 1
    return dict(sorted(counts.items()))


def cheapest(vehicles, days):
    """The vehicle with the lowest cost for `days`, or None for an empty list. The first wins a tie."""
    best = None
    for vehicle in vehicles:
        if best is None or vehicle.rental_cost(days) < best.rental_cost(days):
            best = vehicle
    return best
