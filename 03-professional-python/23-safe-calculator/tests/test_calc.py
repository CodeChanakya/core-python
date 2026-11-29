import unittest

import calc
from calc import CalcError, MathDomainError, ParseError


class ParseTest(unittest.TestCase):
    def test_whole_number(self):
        self.assertEqual(calc.parse_number(" 42 "), 42)
        self.assertIsInstance(calc.parse_number("42"), int)

    def test_decimal(self):
        self.assertEqual(calc.parse_number("2.5"), 2.5)

    def test_negative(self):
        self.assertEqual(calc.parse_number("-3"), -3)

    def test_text_is_refused_with_a_clear_message(self):
        with self.assertRaisesRegex(ParseError, "'abc' is not a number"):
            calc.parse_number("abc")

    def test_empty_text_is_refused(self):
        with self.assertRaises(ParseError):
            calc.parse_number("")

    def test_the_original_error_is_kept_as_the_cause(self):
        try:
            calc.parse_number("abc")
        except ParseError as error:
            self.assertIsInstance(error.__cause__, ValueError)


class ApplyTest(unittest.TestCase):
    def test_each_operator(self):
        cases = [("+", 7, 3, 10), ("-", 7, 3, 4), ("*", 7, 3, 21), ("//", 7, 3, 2), ("%", 7, 3, 1), ("**", 2, 5, 32)]
        for operator, left, right, expected in cases:
            self.assertEqual(calc.apply(operator, left, right), expected, operator)

    def test_true_division(self):
        self.assertEqual(calc.apply("/", 10, 4), 2.5)

    def test_divide_by_zero_becomes_our_error(self):
        for operator in ("/", "//", "%"):
            with self.assertRaisesRegex(MathDomainError, "divide by zero"):
                calc.apply(operator, 1, 0)

    def test_zero_divided_by_something_is_fine(self):
        self.assertEqual(calc.apply("/", 0, 5), 0)

    def test_unknown_operator(self):
        with self.assertRaises(ParseError):
            calc.apply("^", 1, 2)

    def test_overflow(self):
        with self.assertRaisesRegex(MathDomainError, "too large"):
            calc.apply("**", 10.0, 400)

    def test_a_huge_exponent_is_refused_before_it_is_calculated(self):
        with self.assertRaisesRegex(MathDomainError, "exponent is too large"):
            calc.apply("**", 2, 100_000_000)

    def test_a_big_but_reasonable_power_is_fine(self):
        self.assertEqual(calc.apply("**", 2, 100), 2 ** 100)

    def test_both_errors_are_calc_errors(self):
        self.assertTrue(issubclass(ParseError, CalcError))
        self.assertTrue(issubclass(MathDomainError, CalcError))
        self.assertFalse(issubclass(ParseError, MathDomainError))


class EvaluateTest(unittest.TestCase):
    def test_three_parts(self):
        self.assertEqual(calc.evaluate("12 + 7"), 19)

    def test_square_root(self):
        self.assertEqual(calc.evaluate("sqrt 144"), 12)

    def test_square_root_of_negative(self):
        with self.assertRaises(MathDomainError):
            calc.evaluate("sqrt -4")

    def test_wrong_shape(self):
        for line in ("", "3 +", "1 + 2 + 3"):
            with self.assertRaises(ParseError, msg=line):
                calc.evaluate(line)


class RunLineTest(unittest.TestCase):
    def test_a_good_line(self):
        self.assertEqual(calc.run_line("12 + 7"), "12 + 7 = 19")

    def test_a_whole_float_is_shown_as_an_integer(self):
        self.assertEqual(calc.run_line("8 / 2"), "8 / 2 = 4")

    def test_a_decimal_stays_a_decimal(self):
        self.assertEqual(calc.run_line("10 / 4"), "10 / 4 = 2.5")

    def test_parse_problem(self):
        self.assertEqual(calc.run_line("abc + 1"), "cannot read that: 'abc' is not a number")

    def test_calculation_problem(self):
        self.assertEqual(calc.run_line("8 / 0"), "cannot calculate: cannot divide by zero")

    def test_it_never_raises(self):
        for line in ("", "   ", "+", "1 +", "x y z", "sqrt", "sqrt -1", "1 / 0", "9 ** 9 ** 9"[:5]):
            self.assertIsInstance(calc.run_line(line), str, line)


class FlowTest(unittest.TestCase):
    def test_success_runs_try_else_finally(self):
        log = []
        self.assertEqual(calc.attempt(calc.evaluate, "1 + 1", log=log), ("ok", 2))
        self.assertEqual(log, ["try", "else", "finally"])

    def test_failure_runs_try_except_finally(self):
        log = []
        status, _ = calc.attempt(calc.evaluate, "1 / 0", log=log)
        self.assertEqual(status, "failed")
        self.assertEqual(log, ["try", "except", "finally"])

    def test_an_unlisted_error_still_runs_finally(self):
        log = []
        with self.assertRaises(KeyError):
            calc.attempt(lambda: {}["x"], log=log)
        self.assertEqual(log, ["try", "finally"])

    def test_safe_divide(self):
        self.assertEqual(calc.safe_divide(9, 3), 3)
        self.assertIsNone(calc.safe_divide(9, 0))
        self.assertEqual(calc.safe_divide(9, 0, default=-1), -1)

    def test_first_number(self):
        self.assertEqual(calc.first_number(["x", "", "4.5"]), 4.5)
        self.assertIsNone(calc.first_number(["x", "y"]))
        self.assertIsNone(calc.first_number([]))


if __name__ == "__main__":
    unittest.main()
