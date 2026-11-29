import unittest

from money import (add_percent, float_sum_error, format_paise, split_bill,
                   to_paise, type_name)


class TypeNameTest(unittest.TestCase):
    def test_common_types(self):
        cases = [(1, "int"), (1.5, "float"), ("a", "str"), (True, "bool"),
                 (None, "NoneType"), ([1], "list"), ((1,), "tuple"), ({1}, "set"), ({}, "dict")]
        for value, name in cases:
            self.assertEqual(type_name(value), name)

    def test_a_bool_is_also_an_int(self):
        self.assertTrue(isinstance(True, int))
        self.assertEqual(True + True, 2)


class ToPaiseTest(unittest.TestCase):
    def test_whole_rupees(self):
        self.assertEqual(to_paise("5"), 500)

    def test_rupees_and_paise(self):
        self.assertEqual(to_paise("19.99"), 1999)

    def test_one_paisa_is_not_lost_to_a_float(self):
        # As a float, 1.15 * 100 is 114.99999999999999, and int() would give 114.
        self.assertEqual(to_paise("1.15"), 115)

    def test_halfway_rounds_up(self):
        self.assertEqual(to_paise("19.995"), 2000)
        self.assertEqual(to_paise("0.005"), 1)

    def test_just_under_halfway_rounds_down(self):
        self.assertEqual(to_paise("19.994"), 1999)

    def test_spaces_are_ignored(self):
        self.assertEqual(to_paise("  7.50 "), 750)

    def test_text_that_is_not_a_number_is_an_error(self):
        with self.assertRaises(Exception):
            to_paise("twelve")


class FormatTest(unittest.TestCase):
    def test_two_decimals_always(self):
        self.assertEqual(format_paise(1999), "19.99")
        self.assertEqual(format_paise(5), "0.05")
        self.assertEqual(format_paise(500), "5.00")

    def test_thousands_separator(self):
        self.assertEqual(format_paise(123456), "1,234.56")

    def test_zero_and_negative(self):
        self.assertEqual(format_paise(0), "0.00")
        self.assertEqual(format_paise(-250), "-2.50")


class AddPercentTest(unittest.TestCase):
    def test_eighteen_percent(self):
        self.assertEqual(add_percent(1999, 18), 2359)  # 1999 * 1.18 = 2358.82

    def test_zero_percent(self):
        self.assertEqual(add_percent(1999, 0), 1999)

    def test_half_a_paisa_rounds_up(self):
        self.assertEqual(add_percent(5, 10), 6)  # 5.5 -> 6


class SplitBillTest(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(split_bill(900, 3), [300, 300, 300])

    def test_left_over_paise_go_to_the_first_people(self):
        self.assertEqual(split_bill(100_000, 3), [33_334, 33_333, 33_333])

    def test_shares_always_add_up_to_the_total(self):
        for total in (0, 1, 7, 100, 99_999):
            for people in (1, 2, 3, 7, 10):
                self.assertEqual(sum(split_bill(total, people)), total)

    def test_shares_differ_by_at_most_one_paisa(self):
        shares = split_bill(1_000, 7)
        self.assertLessEqual(max(shares) - min(shares), 1)

    def test_one_person_pays_everything(self):
        self.assertEqual(split_bill(1234, 1), [1234])

    def test_nobody_to_split_between_is_an_error(self):
        with self.assertRaises(ValueError):
            split_bill(100, 0)


class FloatProblemTest(unittest.TestCase):
    def test_the_float_sum_is_not_exactly_zero_point_three(self):
        self.assertNotEqual(0.1 + 0.2, 0.3)

    def test_the_error_is_tiny_but_real(self):
        self.assertNotEqual(float_sum_error(), "0")


if __name__ == "__main__":
    unittest.main()
