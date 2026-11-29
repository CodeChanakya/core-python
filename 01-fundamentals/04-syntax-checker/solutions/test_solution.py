import unittest

from solution import first_error_line, is_valid, reserved_words_in


class SolutionTest(unittest.TestCase):
    def test_is_valid(self):
        self.assertTrue(is_valid("x = 1"))
        self.assertFalse(is_valid("x ="))

    def test_reserved_words_in_order_without_repeats(self):
        text = "if x: return None if y else None"
        self.assertEqual(reserved_words_in(text), ["if", "return", "None", "else"])

    def test_no_reserved_words(self):
        self.assertEqual(reserved_words_in("total price"), [])

    def test_first_error_line(self):
        self.assertEqual(first_error_line("a = 1\nb = (2\n"), 2)
        self.assertIsNone(first_error_line("a = 1"))


if __name__ == "__main__":
    unittest.main()
