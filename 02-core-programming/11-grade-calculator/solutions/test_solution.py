import unittest

from solution import fizzbuzz_word, is_leap_year, plus_minus_grade


class SolutionTest(unittest.TestCase):
    def test_leap_years(self):
        for year, expected in {2024: True, 2023: False, 1900: False, 2000: True}.items():
            self.assertEqual(is_leap_year(year), expected, year)

    def test_plus_and_minus(self):
        self.assertEqual(plus_minus_grade(89), "B+")
        self.assertEqual(plus_minus_grade(75), "B-")
        self.assertEqual(plus_minus_grade(82), "B")
        self.assertEqual(plus_minus_grade(95), "A")
        self.assertEqual(plus_minus_grade(10), "F")

    def test_fizzbuzz(self):
        self.assertEqual([fizzbuzz_word(n) for n in (3, 5, 15, 7)], ["Fizz", "Buzz", "FizzBuzz", "7"])


if __name__ == "__main__":
    unittest.main()
