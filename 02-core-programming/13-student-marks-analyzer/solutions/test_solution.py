import unittest

from solution import moving_average, remove_all, second_highest


class SolutionTest(unittest.TestCase):
    def test_second_highest(self):
        self.assertEqual(second_highest([90, 70, 90, 80]), 80)
        self.assertIsNone(second_highest([50, 50]))
        self.assertIsNone(second_highest([]))

    def test_remove_all(self):
        data = [1, 2, 1, 3, 1]
        self.assertEqual(remove_all(data, 1), [2, 3])
        self.assertEqual(data, [1, 2, 1, 3, 1])

    def test_moving_average(self):
        self.assertEqual(moving_average([2, 4, 6, 8], 2), [3, 5, 7])
        self.assertEqual(moving_average([1, 2], 3), [])

    def test_bad_window(self):
        with self.assertRaises(ValueError):
            moving_average([1, 2, 3], 0)


if __name__ == "__main__":
    unittest.main()
