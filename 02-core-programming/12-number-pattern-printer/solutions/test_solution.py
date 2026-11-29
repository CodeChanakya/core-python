import unittest

from solution import count_collatz_steps, diamond, reverse_triangle


class SolutionTest(unittest.TestCase):
    def test_reverse_triangle(self):
        self.assertEqual(reverse_triangle(3), ["***", "**", "*"])

    def test_diamond(self):
        self.assertEqual(diamond(3), ["  *", " ***", "*****", " ***", "  *"])

    def test_diamond_of_one_is_a_single_star(self):
        self.assertEqual(diamond(1), ["*"])

    def test_collatz_count(self):
        self.assertEqual(count_collatz_steps(6), 8)
        self.assertEqual(count_collatz_steps(1), 0)

    def test_collatz_gives_up(self):
        with self.assertRaises(ValueError):
            count_collatz_steps(27, limit=10)


if __name__ == "__main__":
    unittest.main()
