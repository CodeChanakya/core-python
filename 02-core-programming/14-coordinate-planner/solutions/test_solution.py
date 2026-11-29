import unittest

from solution import centroid, farthest_pair, sort_by_distance


class SolutionTest(unittest.TestCase):
    def test_farthest_pair(self):
        self.assertEqual(farthest_pair([(0, 0), (1, 1), (10, 10)]), ((0, 0), (10, 10)))

    def test_farthest_needs_two_points(self):
        with self.assertRaises(ValueError):
            farthest_pair([(1, 1)])

    def test_centroid(self):
        self.assertEqual(centroid([(0, 0), (4, 0), (4, 4), (0, 4)]), (2.0, 2.0))

    def test_centroid_of_nothing(self):
        with self.assertRaises(ValueError):
            centroid([])

    def test_sort_by_distance(self):
        self.assertEqual(sort_by_distance((0, 0), [(5, 5), (1, 1), (3, 0)]), [(1, 1), (3, 0), (5, 5)])


if __name__ == "__main__":
    unittest.main()
