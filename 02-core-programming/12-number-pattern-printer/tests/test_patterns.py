import unittest

import patterns


class ShapeTest(unittest.TestCase):
    def test_triangle(self):
        self.assertEqual(patterns.triangle(3), ["*", "**", "***"])

    def test_triangle_with_no_rows_is_empty(self):
        self.assertEqual(patterns.triangle(0), [])

    def test_pyramid(self):
        self.assertEqual(patterns.pyramid(3), ["  *", " ***", "*****"])

    def test_pyramid_is_centred_on_one_column(self):
        lines = patterns.pyramid(6)
        self.assertEqual(len(lines[-1]), 11)
        for line in lines:
            self.assertEqual(line[5], "*")

    def test_staircase(self):
        self.assertEqual(patterns.number_staircase(4), ["1", "12", "123", "1234"])


class TableAndFizzBuzzTest(unittest.TestCase):
    def test_table_lines(self):
        self.assertEqual(patterns.multiplication_table(7, 3), ["7 x 1 = 7", "7 x 2 = 14", "7 x 3 = 21"])

    def test_table_defaults_to_ten_lines(self):
        self.assertEqual(len(patterns.multiplication_table(5)), 10)

    def test_fizzbuzz(self):
        self.assertEqual(patterns.fizzbuzz(15)[2], "Fizz")
        self.assertEqual(patterns.fizzbuzz(15)[4], "Buzz")
        self.assertEqual(patterns.fizzbuzz(15)[14], "FizzBuzz")
        self.assertEqual(patterns.fizzbuzz(15)[0], "1")

    def test_fizzbuzz_length(self):
        self.assertEqual(len(patterns.fizzbuzz(100)), 100)


class WhileLoopTest(unittest.TestCase):
    def test_digit_sum(self):
        self.assertEqual(patterns.digit_sum(1234), 10)
        self.assertEqual(patterns.digit_sum(999), 27)

    def test_digit_sum_of_zero_and_negative(self):
        self.assertEqual(patterns.digit_sum(0), 0)
        self.assertEqual(patterns.digit_sum(-45), 9)

    def test_collatz_chain(self):
        self.assertEqual(patterns.collatz_steps(6), [6, 3, 10, 5, 16, 8, 4, 2, 1])

    def test_collatz_of_one_is_just_one(self):
        self.assertEqual(patterns.collatz_steps(1), [1])

    def test_collatz_refuses_zero(self):
        with self.assertRaises(ValueError):
            patterns.collatz_steps(0)


class BreakAndContinueTest(unittest.TestCase):
    def test_first_multiple_above(self):
        self.assertEqual(patterns.first_multiple_above(7, 50), 56)

    def test_an_exact_multiple_is_not_above(self):
        self.assertEqual(patterns.first_multiple_above(5, 20), 25)

    def test_odd_numbers(self):
        self.assertEqual(patterns.odd_numbers(10), [1, 3, 5, 7, 9])

    def test_primes(self):
        self.assertEqual(patterns.primes_up_to(30), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_primes_below_two(self):
        self.assertEqual(patterns.primes_up_to(1), [])

    def test_two_is_prime(self):
        self.assertEqual(patterns.primes_up_to(2), [2])


if __name__ == "__main__":
    unittest.main()
