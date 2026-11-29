import unittest

from vehicles import (Car, ElectricCar, Motorcycle, Truck, Vehicle, cheapest,
                      count_by_kind, describe_all, total_rental)


class VehicleTest(unittest.TestCase):
    def test_base_cost(self):
        self.assertEqual(Vehicle("B", "M", 2000).rental_cost(3), 3000)

    def test_zero_days_refused(self):
        with self.assertRaises(ValueError):
            Vehicle("B", "M", 2000).rental_cost(0)

    def test_age(self):
        self.assertEqual(Vehicle("B", "M", 2000).age(2026), 26)

    def test_too_early_a_year_is_refused(self):
        with self.assertRaises(ValueError):
            Vehicle("B", "M", 1800)

    def test_describe(self):
        self.assertEqual(Vehicle("B", "M", 2000).describe(), "2000 B M (vehicle, 4 wheels)")


class CarTest(unittest.TestCase):
    def test_inherited_fields_and_its_own(self):
        car = Car("Maruti", "Swift", 2022, doors=5)
        self.assertEqual((car.brand, car.model, car.year, car.doors), ("Maruti", "Swift", 2022, 5))

    def test_default_doors(self):
        self.assertEqual(Car("B", "M", 2020).doors, 4)

    def test_cost_for_a_few_days(self):
        self.assertEqual(Car("B", "M", 2020).rental_cost(3), 6000)

    def test_week_discount_starts_at_seven_days(self):
        car = Car("B", "M", 2020)
        self.assertEqual(car.rental_cost(6), 12000)
        self.assertEqual(car.rental_cost(7), 12600)          # 14,000 less 10%

    def test_the_parents_checks_still_apply(self):
        with self.assertRaises(ValueError):
            Car("B", "M", 2020).rental_cost(0)

    def test_describe_extends_the_parent(self):
        self.assertEqual(Car("B", "M", 2020).describe(), "2020 B M (car, 4 wheels), 4 doors")

    def test_str_is_inherited_and_uses_the_childs_describe(self):
        self.assertEqual(str(Car("B", "M", 2020)), "2020 B M (car, 4 wheels), 4 doors")


class OtherChildrenTest(unittest.TestCase):
    def test_motorcycle_has_two_wheels(self):
        self.assertEqual(Motorcycle("B", "M", 2020).wheels, 2)

    def test_motorcycle_prices(self):
        self.assertEqual(Motorcycle("B", "M", 2020).rental_cost(2), 1600)
        self.assertEqual(Motorcycle("B", "M", 2020, sidecar=True).rental_cost(2), 2000)

    def test_truck_price_depends_on_capacity(self):
        self.assertEqual(Truck("B", "M", 2020, 10).rental_cost(1), 6000)
        self.assertEqual(Truck("B", "M", 2020, 2).rental_cost(2), 10400)

    def test_truck_must_carry_something(self):
        with self.assertRaises(ValueError):
            Truck("B", "M", 2020, 0)


class ElectricCarTest(unittest.TestCase):
    def test_all_levels_of_setup_ran(self):
        ev = ElectricCar("B", "M", 2024, 40, doors=5)
        self.assertEqual((ev.brand, ev.doors, ev.battery_kwh), ("B", 5, 40))

    def test_price_uses_the_car_rule_plus_charging(self):
        ev = ElectricCar("B", "M", 2024, 40)
        self.assertEqual(ev.rental_cost(2), 5000 + 300)
        self.assertEqual(ev.rental_cost(7), 17500 * 90 // 100 + 1050)

    def test_describe_adds_to_the_cars_text(self):
        self.assertEqual(ElectricCar("B", "M", 2024, 40).describe(),
                         "2024 B M (electric car, 4 wheels), 4 doors, 40 kWh")

    def test_the_chain(self):
        names = [cls.__name__ for cls in ElectricCar.__mro__]
        self.assertEqual(names, ["ElectricCar", "Car", "Vehicle", "object"])


class RelationshipTest(unittest.TestCase):
    def test_isinstance_follows_the_chain(self):
        ev = ElectricCar("B", "M", 2024, 40)
        self.assertTrue(isinstance(ev, Car) and isinstance(ev, Vehicle))
        self.assertFalse(isinstance(ev, Truck))

    def test_type_does_not_follow_the_chain(self):
        self.assertIs(type(ElectricCar("B", "M", 2024, 40)), ElectricCar)
        self.assertIsNot(type(ElectricCar("B", "M", 2024, 40)), Car)

    def test_issubclass(self):
        self.assertTrue(issubclass(ElectricCar, Vehicle))
        self.assertFalse(issubclass(Car, ElectricCar))

    def test_class_attribute_lookup(self):
        self.assertEqual((Vehicle.daily_rate, Car.daily_rate), (1000, 2000))
        self.assertEqual(ElectricCar.wheels, 4)           # not set in ElectricCar or Car: found in Vehicle


class FleetFunctionsTest(unittest.TestCase):
    FLEET = [Car("B", "A", 2020), Motorcycle("B", "B", 2020), Truck("B", "C", 2020, 1), Car("B", "D", 2020)]

    def test_describe_all_uses_each_childs_own_describe(self):
        lines = describe_all(self.FLEET)
        self.assertIn("motorcycle", lines[1])
        self.assertIn("4 doors", lines[0])

    def test_total(self):
        self.assertEqual(total_rental(self.FLEET, 1), 2000 + 800 + 5100 + 2000)

    def test_total_of_nothing(self):
        self.assertEqual(total_rental([], 3), 0)

    def test_count_by_kind(self):
        self.assertEqual(count_by_kind(self.FLEET), {"car": 2, "motorcycle": 1, "truck": 1})

    def test_cheapest_and_tie(self):
        self.assertEqual(cheapest(self.FLEET, 1).model, "B")
        self.assertEqual(cheapest([Car("B", "X", 2020), Car("B", "Y", 2020)], 1).model, "X")
        self.assertIsNone(cheapest([], 1))


if __name__ == "__main__":
    unittest.main()
