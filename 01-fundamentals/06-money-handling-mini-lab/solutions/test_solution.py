import unittest
from decimal import Decimal

from solution import exact_total, is_close, split_with_names


class SolutionTest(unittest.TestCase):
    def test_floats_that_should_be_equal_are_close(self):
        self.assertTrue(is_close(0.1 + 0.2, 0.3))
        self.assertFalse(is_close(0.3, 0.4))

    def test_a_hundred_ten_paise_prices_add_up_exactly(self):
        self.assertEqual(exact_total(["0.10"] * 100), Decimal("10.00"))

    def test_adding_the_same_prices_as_floats_one_by_one_does_not(self):
        running = 0.0
        for _ in range(100):
            running += 0.10
        self.assertNotEqual(running, 10.0)

    def test_empty_list_totals_zero(self):
        self.assertEqual(exact_total([]), Decimal("0.00"))

    def test_split_with_names(self):
        self.assertEqual(split_with_names(100_000, ["Asha", "Bilal", "Chitra"]),
                         ["Asha: 333.34", "Bilal: 333.33", "Chitra: 333.33"])


if __name__ == "__main__":
    unittest.main()
