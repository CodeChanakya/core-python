import unittest

from solution import common_to_all, first_duplicate, is_pangram


class SolutionTest(unittest.TestCase):
    def test_first_duplicate(self):
        self.assertEqual(first_duplicate([3, 1, 4, 1, 5, 3]), 1)
        self.assertIsNone(first_duplicate([1, 2, 3]))

    def test_common_to_all(self):
        self.assertEqual(common_to_all([[1, 2, 3], [2, 3, 4], [3, 2, 9]]), [2, 3])
        self.assertEqual(common_to_all([]), [])

    def test_pangram(self):
        self.assertTrue(is_pangram("The quick brown fox jumps over the lazy dog"))
        self.assertFalse(is_pangram("Hello world"))


if __name__ == "__main__":
    unittest.main()
