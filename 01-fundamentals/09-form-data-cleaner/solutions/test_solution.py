import unittest

from solution import parse_list, parse_money, safe_int


class SolutionTest(unittest.TestCase):
    def test_safe_int(self):
        self.assertEqual(safe_int("12"), 12)
        self.assertIsNone(safe_int("x"))
        self.assertEqual(safe_int("x", default=0), 0)
        self.assertEqual(safe_int("3.5", default=-1), -1)

    def test_parse_money(self):
        self.assertEqual(parse_money("1,299.50"), 1299.5)
        self.assertEqual(parse_money(" 99 "), 99.0)

    def test_parse_money_refuses_words(self):
        with self.assertRaises(ValueError):
            parse_money("free")

    def test_parse_list(self):
        self.assertEqual(parse_list("3, 5, x, 8"), ([3, 5, 8], ["x"]))
        self.assertEqual(parse_list(""), ([], [""]))


if __name__ == "__main__":
    unittest.main()
