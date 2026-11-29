import unittest

from solution import group_by_length, only_digits, pairs_that_sum


class SolutionTest(unittest.TestCase):
    def test_only_digits(self):
        self.assertEqual(only_digits("07-24 x"), "0724")
        self.assertEqual(only_digits("abc"), "")

    def test_group_by_length(self):
        self.assertEqual(group_by_length(["a", "bb", "c", "dd", "eee"]),
                         {1: ["a", "c"], 2: ["bb", "dd"], 3: ["eee"]})

    def test_group_by_length_of_nothing(self):
        self.assertEqual(group_by_length([]), {})

    def test_pairs_that_sum(self):
        self.assertEqual(pairs_that_sum([1, 2, 3, 4, 5], 6), [(1, 5), (2, 4)])

    def test_pairs_use_each_position_once(self):
        self.assertEqual(pairs_that_sum([3], 6), [])


if __name__ == "__main__":
    unittest.main()
