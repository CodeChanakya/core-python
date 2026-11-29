import unittest

from solution import anagram_groups, sliding_sums, top_per_letter


class SolutionTest(unittest.TestCase):
    def test_anagrams(self):
        words = ["listen", "silent", "enlist", "google", "gogole", "cat", "act", "dog"]
        self.assertEqual(anagram_groups(words), [["act", "cat"], ["enlist", "listen", "silent"], ["gogole", "google"]])

    def test_anagrams_none(self):
        self.assertEqual(anagram_groups(["a", "b"]), [])

    def test_top_per_letter(self):
        text = "apple ant apple bee bee bat bat"
        self.assertEqual(top_per_letter(text), {"a": ("apple", 2), "b": ("bat", 2)})

    def test_sliding_sums(self):
        self.assertEqual(sliding_sums([1, 2, 3, 4, 5], 3), [6, 9, 12])
        self.assertEqual(sliding_sums([1, 2], 3), [])
        self.assertEqual(sliding_sums([4, 5], 1), [4, 5])

    def test_sliding_sums_rejects_zero(self):
        with self.assertRaises(ValueError):
            sliding_sums([1], 0)


if __name__ == "__main__":
    unittest.main()
