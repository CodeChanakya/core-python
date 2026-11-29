import unittest

from solution import average_of, discount, power


class SolutionTest(unittest.TestCase):
    def test_discount_default(self):
        self.assertEqual(discount(200), 180)

    def test_discount_percent_and_minimum(self):
        self.assertEqual(discount(200, 50), 100)
        self.assertEqual(discount(200, 90, minimum=50), 50)

    def test_minimum_must_be_named(self):
        with self.assertRaises(TypeError):
            discount(200, 10, 50)

    def test_average_of(self):
        self.assertEqual(average_of(2, 4, 9), 5)
        self.assertEqual(average_of(7), 7)

    def test_average_of_nothing(self):
        with self.assertRaises(ValueError):
            average_of()

    def test_power(self):
        self.assertEqual(power(2, 10), 1024)
        self.assertEqual(power(5, 0), 1)
        self.assertEqual(power(2, -2), 0.25)


if __name__ == "__main__":
    unittest.main()
