import unittest

import tracker

MON = {"a", "b", "c"}
TUE = {"b", "c", "d"}
WED = {"c", "d", "e"}


class OperationsTest(unittest.TestCase):
    def test_unique_removes_repeats(self):
        self.assertEqual(tracker.unique(["a", "a", "b", "a"]), {"a", "b"})

    def test_unique_of_nothing(self):
        self.assertEqual(tracker.unique([]), set())

    def test_returning(self):
        self.assertEqual(tracker.returning(MON, TUE), {"b", "c"})

    def test_new_visitors(self):
        self.assertEqual(tracker.new_visitors(TUE, MON), {"d"})

    def test_lost_visitors(self):
        self.assertEqual(tracker.lost_visitors(MON, TUE), {"a"})

    def test_one_side_only(self):
        self.assertEqual(tracker.came_on_one_side_only(MON, TUE), {"a", "d"})

    def test_ever_seen(self):
        self.assertEqual(tracker.ever_seen(MON, TUE, WED), {"a", "b", "c", "d", "e"})

    def test_ever_seen_with_no_days(self):
        self.assertEqual(tracker.ever_seen(), set())


class GroupQuestionsTest(unittest.TestCase):
    def test_came_every_day(self):
        self.assertEqual(tracker.came_every_day(MON, TUE, WED), {"c"})

    def test_came_every_day_does_not_change_the_first_day(self):
        before = set(MON)
        tracker.came_every_day(MON, TUE, WED)
        self.assertEqual(MON, before)

    def test_came_every_day_with_no_days(self):
        self.assertEqual(tracker.came_every_day(), set())

    def test_exactly_once(self):
        self.assertEqual(tracker.came_exactly_once(MON, TUE, WED), {"a", "e"})

    def test_is_regular(self):
        self.assertTrue(tracker.is_regular("c", MON, TUE, WED))
        self.assertFalse(tracker.is_regular("a", MON, TUE, WED))

    def test_subset(self):
        self.assertTrue(tracker.all_of_group_came({"c", "d"}, WED))
        self.assertFalse(tracker.all_of_group_came({"c", "a"}, WED))

    def test_an_empty_group_always_came(self):
        self.assertTrue(tracker.all_of_group_came(set(), WED))


class SetBehaviourTest(unittest.TestCase):
    def test_order_does_not_matter(self):
        self.assertEqual({1, 2, 3}, {3, 2, 1})

    def test_empty_braces_are_a_dict(self):
        self.assertIsInstance({}, dict)
        self.assertIsInstance(set(), set)

    def test_remove_missing_item_fails_but_discard_does_not(self):
        s = {1}
        s.discard(5)
        with self.assertRaises(KeyError):
            s.remove(5)

    def test_a_list_cannot_go_in_a_set(self):
        with self.assertRaises(TypeError):
            {[1, 2]}


if __name__ == "__main__":
    unittest.main()
