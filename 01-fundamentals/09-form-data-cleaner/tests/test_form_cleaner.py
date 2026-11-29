import unittest

from form_cleaner import clean_row, to_bool, to_float, to_int


class ToIntTest(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(to_int("29"), 29)

    def test_spaces_and_signs(self):
        self.assertEqual(to_int(" 29 "), 29)
        self.assertEqual(to_int("-5"), -5)
        self.assertEqual(to_int("+5"), 5)

    def test_underscores_as_in_code(self):
        self.assertEqual(to_int("1_000"), 1000)

    def test_a_fraction_is_refused(self):
        with self.assertRaises(ValueError):
            to_int("3.5")

    def test_empty_and_words_are_refused(self):
        for text in ("", "   ", "ten", "1,000"):
            with self.assertRaises(ValueError, msg=text):
                to_int(text)


class ToFloatTest(unittest.TestCase):
    def test_decimals_and_whole_numbers(self):
        self.assertEqual(to_float("3.5"), 3.5)
        self.assertEqual(to_float("3"), 3.0)
        self.assertIsInstance(to_float("3"), float)

    def test_scientific_notation(self):
        self.assertEqual(to_float("1e3"), 1000.0)

    def test_nan_and_infinity_are_refused(self):
        for text in ("nan", "inf", "-inf"):
            with self.assertRaises(ValueError, msg=text):
                to_float(text)

    def test_words_are_refused(self):
        with self.assertRaises(ValueError):
            to_float("many")


class ToBoolTest(unittest.TestCase):
    def test_yes_words(self):
        for text in ("yes", "Y", "TRUE", "on", "1", " yes "):
            self.assertIs(to_bool(text), True, text)

    def test_no_words(self):
        for text in ("no", "N", "False", "off", "0"):
            self.assertIs(to_bool(text), False, text)

    def test_the_plain_bool_function_gets_this_wrong(self):
        self.assertTrue(bool("no"))
        self.assertTrue(bool("False"))
        self.assertFalse(to_bool("no"))

    def test_unknown_word_is_refused(self):
        with self.assertRaises(ValueError):
            to_bool("maybe")

    def test_empty_is_refused(self):
        with self.assertRaises(ValueError):
            to_bool("")


class CleanRowTest(unittest.TestCase):
    GOOD = {"name": "Asha", "age": "29", "salary": "52000.5", "newsletter": "yes"}

    def test_a_good_row(self):
        values, problems = clean_row(self.GOOD)
        self.assertEqual(problems, [])
        self.assertEqual(values, {"name": "Asha", "age": 29, "salary": 52000.5, "newsletter": True})

    def test_name_is_trimmed(self):
        values, _ = clean_row({**self.GOOD, "name": "  Asha  "})
        self.assertEqual(values["name"], "Asha")

    def test_every_problem_is_reported_not_just_the_first(self):
        values, problems = clean_row({"name": "", "age": "twenty", "salary": "-5", "newsletter": "maybe"})
        self.assertEqual(len(problems), 4)
        self.assertEqual(values, {})

    def test_good_fields_survive_a_bad_one(self):
        values, problems = clean_row({**self.GOOD, "age": "x"})
        self.assertEqual(len(problems), 1)
        self.assertEqual(values["name"], "Asha")
        self.assertNotIn("age", values)

    def test_age_range(self):
        for age, ok in (("0", True), ("130", True), ("131", False), ("-1", False)):
            _, problems = clean_row({**self.GOOD, "age": age})
            self.assertEqual(problems == [], ok, age)

    def test_negative_salary_is_out_of_range(self):
        _, problems = clean_row({**self.GOOD, "salary": "-0.01"})
        self.assertEqual(len(problems), 1)
        self.assertIn("out of range", problems[0])

    def test_missing_fields_are_problems_not_crashes(self):
        values, problems = clean_row({})
        self.assertEqual(len(problems), 4)

    def test_the_message_names_the_field_and_the_bad_text(self):
        _, problems = clean_row({**self.GOOD, "age": "3.5"})
        self.assertEqual(problems, ["age: '3.5' is not a valid int"])


if __name__ == "__main__":
    unittest.main()
