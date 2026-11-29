import unittest

from calc import MathDomainError, ParseError
from solution import NegativeAmountError, average, check_amount, percentage


class SolutionTest(unittest.TestCase):
    def test_average_skips_bad_texts(self):
        self.assertEqual(average(["2", "x", "4"]), 3)

    def test_average_with_nothing_valid(self):
        with self.assertRaises(ParseError):
            average(["x", ""])

    def test_percentage(self):
        self.assertEqual(percentage(25, 200), 12.5)

    def test_percentage_of_zero(self):
        with self.assertRaises(MathDomainError):
            percentage(1, 0)

    def test_custom_error_is_a_value_error(self):
        self.assertTrue(issubclass(NegativeAmountError, ValueError))
        with self.assertRaisesRegex(NegativeAmountError, "-5"):
            check_amount(-5)
        self.assertEqual(check_amount(0), 0)


if __name__ == "__main__":
    unittest.main()
