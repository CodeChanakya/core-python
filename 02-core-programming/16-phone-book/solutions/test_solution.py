import unittest

from solution import invert, most_common, word_counts


class SolutionTest(unittest.TestCase):
    def test_word_counts(self):
        self.assertEqual(word_counts("The cat. The dog! the end"), {"the": 3, "cat": 1, "dog": 1, "end": 1})

    def test_word_counts_of_nothing(self):
        self.assertEqual(word_counts(""), {})

    def test_invert(self):
        self.assertEqual(invert({"a": 1, "b": 2, "c": 1}), {1: ["a", "c"], 2: ["b"]})

    def test_most_common(self):
        self.assertEqual(most_common({"x": 2, "y": 5, "z": 5}), "y")

    def test_most_common_of_nothing(self):
        with self.assertRaises(ValueError):
            most_common({})


if __name__ == "__main__":
    unittest.main()
