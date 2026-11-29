import unittest

from solution import Bicycle, LuxuryCar, oldest
from vehicles import Car, Vehicle


class SolutionTest(unittest.TestCase):
    def test_bicycle(self):
        bike = Bicycle("Hero", "Sprint", 2022, gears=21)
        self.assertEqual(bike.rental_cost(2), 300)
        self.assertEqual(bike.describe(), "2022 Hero Sprint (bicycle, 2 wheels), 21 gears")
        self.assertIsInstance(bike, Vehicle)

    def test_luxury_car_inherits_the_weekly_discount(self):
        car = LuxuryCar("B", "M", 2020)
        self.assertEqual(car.rental_cost(1), 3000)
        self.assertEqual(car.rental_cost(7), 12600 * 3 // 2)

    def test_luxury_car_is_a_car(self):
        self.assertIsInstance(LuxuryCar("B", "M", 2020), Car)

    def test_oldest(self):
        fleet = [Car("B", "New", 2023), Car("B", "Old", 2010), Car("B", "Mid", 2016)]
        self.assertEqual(oldest(fleet, 2026).model, "Old")
        self.assertIsNone(oldest([], 2026))


if __name__ == "__main__":
    unittest.main()
