import unittest

import toolkit

REGISTER = [
    {"name": "B", "marks": 70, "age": 22},
    {"name": "A", "marks": 90, "age": 20},
    {"name": "C", "marks": 70, "age": 21},
    {"name": "D", "marks": 90, "age": 19},
]


def names(records):
    return [r["name"] for r in records]


class SortByTest(unittest.TestCase):
    def test_sort_by_name(self):
        self.assertEqual(names(toolkit.sort_by(REGISTER, "name")), ["A", "B", "C", "D"])

    def test_reverse(self):
        self.assertEqual(names(toolkit.sort_by(REGISTER, "age", reverse=True)), ["B", "C", "A", "D"])

    def test_ties_keep_input_order(self):
        self.assertEqual(names(toolkit.sort_by(REGISTER, "marks")), ["B", "C", "A", "D"])

    def test_the_input_is_not_reordered(self):
        toolkit.sort_by(REGISTER, "name")
        self.assertEqual(names(REGISTER), ["B", "A", "C", "D"])

    def test_two_keys_marks_then_name(self):
        self.assertEqual(names(toolkit.best_first_then_name(REGISTER)), ["A", "D", "B", "C"])

    def test_itemgetter_gives_the_same_order(self):
        self.assertEqual(toolkit.sort_by_field_fast(REGISTER, "age"), toolkit.sort_by(REGISTER, "age"))

    def test_a_missing_field_is_an_error(self):
        with self.assertRaises(KeyError):
            toolkit.sort_by(REGISTER, "height")

    def test_empty_list(self):
        self.assertEqual(toolkit.sort_by([], "name"), [])

    def test_top_n(self):
        top = toolkit.top_n(REGISTER, 2, key=lambda r: r["age"])
        self.assertEqual(names(top), ["B", "C"])


class WordsTest(unittest.TestCase):
    def test_default_sort_puts_capitals_first(self):
        self.assertEqual(sorted(["b", "A", "a"]), ["A", "a", "b"])

    def test_sort_words_ignores_case(self):
        self.assertEqual(toolkit.sort_words(["pear", "Apple", "fig"]), ["Apple", "fig", "pear"])

    def test_length_then_alpha(self):
        self.assertEqual(toolkit.sort_by_length_then_alpha(["ccc", "a", "bb", "aa"]), ["a", "aa", "bb", "ccc"])


class FunctionsAsValuesTest(unittest.TestCase):
    def test_apply_all(self):
        self.assertEqual(toolkit.apply_all([len, str.upper], "abc"), [3, "ABC"])

    def test_apply_all_with_no_functions(self):
        self.assertEqual(toolkit.apply_all([], 5), [])

    def test_compose_runs_left_then_right(self):
        add_then_double = toolkit.compose(lambda n: n + 1, lambda n: n * 2)
        self.assertEqual(add_then_double(3), 8)

    def test_squares_of_evens(self):
        self.assertEqual(toolkit.squares_of_evens([1, 2, 3, 4]), [4, 16])

    def test_product(self):
        self.assertEqual(toolkit.product([1, 2, 3, 4]), 24)
        self.assertEqual(toolkit.product([]), 1)


class BubbleSortTest(unittest.TestCase):
    def test_sorts(self):
        self.assertEqual(toolkit.bubble_sort([5, 2, 9, 1]), [1, 2, 5, 9])

    def test_agrees_with_sorted_on_many_inputs(self):
        for data in ([], [1], [2, 1], [3, 3, 1], list(range(10, 0, -1)), [5, 1, 4, 1, 5, 9, 2, 6]):
            self.assertEqual(toolkit.bubble_sort(data), sorted(data), data)

    def test_with_a_key(self):
        self.assertEqual(toolkit.bubble_sort(["ccc", "a", "bb"], key=len), ["a", "bb", "ccc"])

    def test_input_is_not_changed(self):
        data = [3, 1, 2]
        toolkit.bubble_sort(data)
        self.assertEqual(data, [3, 1, 2])

    def test_stable_for_equal_keys(self):
        self.assertEqual(toolkit.bubble_sort(["bb", "aa", "c"], key=len), ["c", "bb", "aa"])


if __name__ == "__main__":
    unittest.main()
