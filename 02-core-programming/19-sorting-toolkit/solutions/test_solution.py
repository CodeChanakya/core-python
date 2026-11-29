import unittest

from solution import selection_sort, sort_by_last_letter, sort_by_two_fields


class SolutionTest(unittest.TestCase):
    def test_last_letter(self):
        self.assertEqual(sort_by_last_letter(["cab", "bad", "dca"]), ["dca", "cab", "bad"])

    def test_two_fields(self):
        rows = [{"a": 2, "b": 1}, {"a": 1, "b": 9}, {"a": 1, "b": 3}]
        self.assertEqual(sort_by_two_fields(rows, "a", "b"),
                         [{"a": 1, "b": 3}, {"a": 1, "b": 9}, {"a": 2, "b": 1}])

    def test_selection_sort_agrees_with_sorted(self):
        for data in ([], [1], [3, 1, 2], [5, 5, 1], list(range(8, 0, -1))):
            self.assertEqual(selection_sort(data), sorted(data), data)

    def test_selection_sort_leaves_the_input_alone(self):
        data = [3, 1, 2]
        selection_sort(data)
        self.assertEqual(data, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
