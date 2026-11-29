import unittest

from solution import caesar, initials, truncate


class SolutionTest(unittest.TestCase):
    def test_initials(self):
        self.assertEqual(initials("asha kumari verma"), "A.K.V.")
        self.assertEqual(initials("  priya  "), "P.")
        self.assertEqual(initials(""), "")

    def test_truncate_short_text_is_unchanged(self):
        self.assertEqual(truncate("hello", 10), "hello")
        self.assertEqual(truncate("hello", 5), "hello")

    def test_truncate_long_text_ends_in_dots(self):
        self.assertEqual(truncate("hello world", 8), "hello...")
        self.assertEqual(len(truncate("hello world", 8)), 8)

    def test_truncate_tiny_limit(self):
        self.assertEqual(truncate("hello", 2), "...")

    def test_caesar(self):
        self.assertEqual(caesar("Hello, World!", 3), "Khoor, Zruog!")

    def test_caesar_round_trip(self):
        self.assertEqual(caesar(caesar("Python", 7), -7), "Python")


if __name__ == "__main__":
    unittest.main()
