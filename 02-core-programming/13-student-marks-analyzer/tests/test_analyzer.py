import unittest

import analyzer


NAMES = ["A", "B", "C", "D"]
MARKS = [80, 60, 100, 60]


class StatsTest(unittest.TestCase):
    def test_total_and_average(self):
        self.assertEqual(analyzer.total(MARKS), 300)
        self.assertEqual(analyzer.average(MARKS), 75)

    def test_average_of_nothing_is_refused(self):
        with self.assertRaises(ValueError):
            analyzer.average([])

    def test_median_odd_and_even(self):
        self.assertEqual(analyzer.median([5, 1, 3]), 3)
        self.assertEqual(analyzer.median([4, 1, 3, 2]), 2.5)

    def test_median_does_not_sort_the_original(self):
        data = [3, 1, 2]
        analyzer.median(data)
        self.assertEqual(data, [3, 1, 2])

    def test_best_and_worst(self):
        self.assertEqual(analyzer.best_and_worst(NAMES, MARKS), (("C", 100), ("B", 60)))

    def test_top(self):
        self.assertEqual(analyzer.top(MARKS, 2), [100, 80])

    def test_top_more_than_exist(self):
        self.assertEqual(analyzer.top([1, 2], 5), [2, 1])

    def test_grade_counts(self):
        self.assertEqual(analyzer.grade_counts([95, 90, 80, 40, 39]), [2, 1, 1, 1])


class RankingTest(unittest.TestCase):
    def test_ranking_is_best_first(self):
        self.assertEqual(analyzer.ranking(NAMES, MARKS)[0], ("C", 100))

    def test_ties_keep_their_original_order(self):
        self.assertEqual([n for n, _ in analyzer.ranking(NAMES, MARKS)], ["C", "A", "B", "D"])

    def test_above_average(self):
        self.assertEqual(analyzer.above_average(NAMES, MARKS), ["A", "C"])

    def test_nobody_is_above_average_when_all_are_equal(self):
        self.assertEqual(analyzer.above_average(["x", "y"], [50, 50]), [])


class CopyAndEditTest(unittest.TestCase):
    def test_curve_returns_a_new_list_and_caps(self):
        original = [96, 50]
        curved = analyzer.with_curve(original, 10)
        self.assertEqual(curved, [100, 60])
        self.assertEqual(original, [96, 50])
        self.assertIsNot(curved, original)

    def test_add_late_mark_changes_both_lists(self):
        names, marks = ["A"], [10]
        analyzer.add_late_mark(marks, names, "B", 20)
        self.assertEqual((names, marks), (["A", "B"], [10, 20]))

    def test_drop_student(self):
        names, marks = ["A", "B", "C"], [10, 20, 30]
        self.assertEqual(analyzer.drop_student(names, marks, "B"), 20)
        self.assertEqual((names, marks), (["A", "C"], [10, 30]))

    def test_drop_unknown_student(self):
        with self.assertRaises(ValueError):
            analyzer.drop_student(["A"], [10], "Z")

    def test_last_three(self):
        self.assertEqual(analyzer.last_three([1, 2, 3, 4, 5]), [3, 4, 5])
        self.assertEqual(analyzer.last_three([1, 2]), [1, 2])


if __name__ == "__main__":
    unittest.main()
