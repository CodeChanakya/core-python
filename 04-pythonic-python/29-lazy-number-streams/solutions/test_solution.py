import unittest

from solution import collatz, every_nth, pairs


class SolutionTest(unittest.TestCase):
    def test_every_nth(self):
        self.assertEqual(list(every_nth(range(10), 3)), [0, 3, 6, 9])
        self.assertEqual(list(every_nth([], 2)), [])

    def test_every_nth_refuses_zero(self):
        with self.assertRaises(ValueError):
            list(every_nth([1], 0))

    def test_pairs(self):
        self.assertEqual(list(pairs([1, 2, 3, 4])), [(1, 2), (2, 3), (3, 4)])
        self.assertEqual(list(pairs([1])), [])
        self.assertEqual(list(pairs([])), [])

    def test_pairs_works_on_a_generator(self):
        self.assertEqual(list(pairs(n for n in range(3))), [(0, 1), (1, 2)])

    def test_collatz(self):
        self.assertEqual(list(collatz(6)), [6, 3, 10, 5, 16, 8, 4, 2, 1])
        self.assertEqual(list(collatz(1)), [1])


if __name__ == "__main__":
    unittest.main()
