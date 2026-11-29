import unittest

from solution import average_price, clamp, is_leap_year, units_for_budget


class SolutionTest(unittest.TestCase):
    def test_leap_years(self):
        cases = {2024: True, 2023: False, 1900: False, 2000: True, 2100: False}
        for year, expected in cases.items():
            self.assertEqual(is_leap_year(year), expected, year)

    def test_average_price(self):
        self.assertEqual(average_price(100), 450)
        self.assertEqual(average_price(0), 0)

    def test_units_for_budget(self):
        self.assertEqual(units_for_budget(45_000), 100)
        self.assertEqual(units_for_budget(45_649), 100)
        self.assertEqual(units_for_budget(45_650), 101)
        self.assertEqual(units_for_budget(0), 0)

    def test_clamp(self):
        self.assertEqual((clamp(5, 0, 10), clamp(-3, 0, 10), clamp(99, 0, 10)), (5, 0, 10))


if __name__ == "__main__":
    unittest.main()
