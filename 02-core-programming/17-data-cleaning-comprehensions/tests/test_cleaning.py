import unittest

import cleaning


class ListCleaningTest(unittest.TestCase):
    def test_clean_names(self):
        self.assertEqual(cleaning.clean_names(["  asha ", "BILAL", ""]), ["Asha", "Bilal"])

    def test_clean_names_of_blanks_only(self):
        self.assertEqual(cleaning.clean_names(["", "   "]), [])

    def test_clean_names_matches_the_loop_version(self):
        raw = [" a b ", "", "C", "  "]
        self.assertEqual(cleaning.clean_names(raw), cleaning.loop_version_of_clean_names(raw))

    def test_to_ints_skips_bad_text(self):
        self.assertEqual(cleaning.to_ints(["34", " 17", "abc", "", "-5", "2.5"]), [34, 17])

    def test_adults_includes_the_limit(self):
        self.assertEqual(cleaning.adults([17, 18, 19]), [18, 19])

    def test_labels(self):
        self.assertEqual(cleaning.age_labels([17, 18]), ["minor", "adult"])

    def test_squares(self):
        self.assertEqual(cleaning.squares([1, 2, 3]), [1, 4, 9])
        self.assertEqual(cleaning.squares([]), [])

    def test_initials(self):
        self.assertEqual(cleaning.initials(["asha rao", "dev"]), ["AR", "D"])


class SetAndDictTest(unittest.TestCase):
    def test_unique_emails(self):
        raw = ["A@x.com ", "a@x.com", "b@x.com", "nope"]
        self.assertEqual(cleaning.unique_emails(raw), {"a@x.com", "b@x.com"})

    def test_name_to_length(self):
        self.assertEqual(cleaning.name_to_length(["Asha", "Dev"]), {"Asha": 4, "Dev": 3})


class NestedTest(unittest.TestCase):
    def test_flatten(self):
        self.assertEqual(cleaning.flatten([[1, 2], [], [3]]), [1, 2, 3])

    def test_transpose(self):
        self.assertEqual(cleaning.transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])

    def test_transpose_of_nothing(self):
        self.assertEqual(cleaning.transpose([]), [])


class GeneratorTest(unittest.TestCase):
    def test_total_age(self):
        self.assertEqual(cleaning.total_age([10, 20]), 30)

    def test_any_minor(self):
        self.assertTrue(cleaning.any_minor([30, 12]))
        self.assertFalse(cleaning.any_minor([30, 40]))
        self.assertFalse(cleaning.any_minor([]))

    def test_a_generator_can_be_used_only_once(self):
        gen = (n for n in range(3))
        self.assertEqual(list(gen), [0, 1, 2])
        self.assertEqual(list(gen), [])

    def test_input_is_not_changed(self):
        raw = [" a ", "b"]
        cleaning.clean_names(raw)
        self.assertEqual(raw, [" a ", "b"])


if __name__ == "__main__":
    unittest.main()
