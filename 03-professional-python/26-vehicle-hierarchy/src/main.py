"""A small fleet, priced and described, with the inheritance chain printed."""
from vehicles import (Car, ElectricCar, Motorcycle, Truck, Vehicle, cheapest,
                      count_by_kind, describe_all, total_rental)


def main():
    fleet = [
        Car("Maruti", "Swift", 2022),
        Car("Tata", "Nexon", 2021, doors=5),
        Motorcycle("Royal Enfield", "Classic", 2020),
        Motorcycle("Bajaj", "Chetak", 2023, sidecar=True),
        Truck("Ashok Leyland", "Boss", 2019, capacity_tons=10),
        ElectricCar("Tata", "Tigor EV", 2024, battery_kwh=26),
    ]

    print("The fleet, each described in its own way:")
    for line in describe_all(fleet):
        print("  ", line)
    print()

    print("Rental cost for 3 days and for 7 days:")
    for vehicle in fleet:
        print(f"   {vehicle.model:<10}{vehicle.rental_cost(3):>8,}{vehicle.rental_cost(7):>9,}")
    print("   total for 3 days:", f"{total_rental(fleet, 3):,}")
    print("   cheapest for 3 days:", cheapest(fleet, 3).model)
    print("   by kind:", count_by_kind(fleet))
    print()

    tigor = fleet[-1]
    print("The chain above an ElectricCar:", " -> ".join(cls.__name__ for cls in type(tigor).__mro__))
    print("isinstance(tigor, ElectricCar):", isinstance(tigor, ElectricCar))
    print("isinstance(tigor, Car)        :", isinstance(tigor, Car))
    print("isinstance(tigor, Vehicle)    :", isinstance(tigor, Vehicle))
    print("isinstance(tigor, Truck)      :", isinstance(tigor, Truck))
    print("type(tigor) is Car            :", type(tigor) is Car, "(type() ignores inheritance)")
    print("issubclass(ElectricCar, Car)  :", issubclass(ElectricCar, Car))
    print()

    print("Who defines what, for the ElectricCar:")
    for name in ("age", "describe", "rental_cost", "wheels", "daily_rate"):
        owner = next(cls for cls in type(tigor).__mro__ if name in vars(cls))
        print(f"   {name:<12} comes from {owner.__name__}")
    print()

    print("Plain Vehicle says:", Vehicle("Generic", "Thing", 2000))
    print("Class attributes: Vehicle", Vehicle.daily_rate, "| Car", Car.daily_rate, "| Truck", Truck.daily_rate)


if __name__ == "__main__":
    main()
