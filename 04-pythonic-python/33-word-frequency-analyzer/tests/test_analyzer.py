import unittest
from collections import Counter

import analyzer as a

TEXT = "The cat sat on the mat. The cat saw a dog, and the dog saw the cat."


class WordsTest(unittest.TestCase):
    def test_lowercase_and_punctuation(self):
        self.assertEqual(a.words("Hello, WORLD! 42 times"), ["hello", "world", "times"])

    def test_apostrophes_stay(self):
        self.assertEqual(a.words("Don't stop"), ["don't", "stop"])

    def test_empty(self):
        self.assertEqual(a.words(""), [])
        self.assertEqual(a.words("... 123 ..."), [])


class CountingTest(unittest.TestCase):
    def test_most_common_skips_stop_words(self):
        top = a.most_common(TEXT, 2)
        self.assertEqual([(e.word, e.count) for e in top], [("cat", 3), ("dog", 2)])

    def test_stop_words_can_be_kept(self):
        top = a.most_common(TEXT, 1, skip_stop_words=False)
        self.assertEqual(tuple(top[0]), ("the", 5))

    def test_ties_are_alphabetical(self):
        self.assertEqual([e.word for e in a.most_common("pear apple plum", 3)], ["apple", "pear", "plum"])

    def test_n_larger_than_the_data(self):
        self.assertEqual(len(a.most_common("one two", 10)), 2)

    def test_counter_matches_the_hand_written_loop(self):
        self.assertEqual(a.count_by_hand(TEXT), dict(Counter(a.words(TEXT))))

    def test_entries_have_names(self):
        entry = a.most_common("go go", 1)[0]
        self.assertEqual((entry.word, entry.count), ("go", 2))
        self.assertEqual(entry[0], "go")

    def test_empty_text(self):
        self.assertEqual(a.most_common(""), [])
        self.assertEqual(a.count_by_hand(""), {})


class GroupingTest(unittest.TestCase):
    def test_by_first_letter(self):
        groups = a.group_by_first_letter("apple avocado banana blueberry cherry apple")
        self.assertEqual(groups, {"a": ["apple", "avocado"], "b": ["banana", "blueberry"], "c": ["cherry"]})

    def test_by_length_needs_sorting_first(self):
        self.assertEqual(a.group_by_length("bb a ccc aa b"), {1: ["a", "b"], 2: ["aa", "bb"], 3: ["ccc"]})

    def test_groupby_without_sorting_splits_groups(self):
        import itertools
        lengths = [len(w) for w in ["aa", "b", "cc"]]
        self.assertEqual([k for k, _ in itertools.groupby(lengths)], [2, 1, 2])


class StreamTest(unittest.TestCase):
    def test_pairs(self):
        self.assertEqual(a.word_pairs("a b a b c"), [("a b", 2), ("b a", 1), ("b c", 1)])

    def test_pairs_of_one_word(self):
        self.assertEqual(a.word_pairs("alone"), [])

    def test_last_words_keeps_only_n(self):
        self.assertEqual(a.last_words("one two three four five", 2), ["four", "five"])
        self.assertEqual(a.last_words("one two", 5), ["one", "two"])

    def test_first_words(self):
        self.assertEqual(a.first_words("one two three four", 2), ["one", "two"])
        self.assertEqual(a.first_words("one", 5), ["one"])

    def test_unique_in_order(self):
        self.assertEqual(a.unique_in_order("b a b c a"), ["b", "a", "c"])

    def test_common_between_uses_smaller_count(self):
        self.assertEqual(a.common_between("a a a b", "a a c"), [("a", 2)])

    def test_zip_longest(self):
        self.assertEqual(a.compare_lengths("aa bbb", "c"), [(2, 1), (3, 0)])

    def test_combinations(self):
        self.assertEqual(len(a.all_pairs_of(range(4))), 6)
        self.assertEqual(a.all_pairs_of("ab"), [("a", "b")])
        self.assertEqual(a.all_pairs_of("a"), [])

    def test_flatten_and_running_counts(self):
        self.assertEqual(a.flatten_sentences("One two. Three."), ["one", "two", "three"])
        self.assertEqual(a.running_counts("a b c"), [1, 2, 3])

    def test_letter_histogram(self):
        self.assertEqual(a.letter_histogram("Aab! b")[:2], [("a", 2), ("b", 2)])
        self.assertEqual(a.letter_histogram("123"), [])


if __name__ == "__main__":
    unittest.main()
