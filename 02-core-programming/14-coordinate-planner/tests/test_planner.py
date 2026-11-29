import unittest

from planner import (ORIGIN, Stop, bounding_box, distance, first_and_rest, manhattan,
                     midpoint, min_max, move, nearest, route_length, swap_axes, visit_counts)


class MeasureTest(unittest.TestCase):
    def test_distance_3_4_5(self):
        self.assertEqual(distance(ORIGIN, (3, 4)), 5.0)

    def test_distance_is_the_same_both_ways(self):
        self.assertEqual(distance((1, 2), (4, 6)), distance((4, 6), (1, 2)))

    def test_distance_to_itself_is_zero(self):
        self.assertEqual(distance((7, 7), (7, 7)), 0)

    def test_manhattan(self):
        self.assertEqual(manhattan((1, 1), (4, 5)), 7)

    def test_midpoint(self):
        self.assertEqual(midpoint((0, 0), (3, 4)), (1.5, 2.0))


class TupleBehaviourTest(unittest.TestCase):
    def test_a_tuple_cannot_be_changed(self):
        point = (1, 2)
        with self.assertRaises(TypeError):
            point[0] = 9

    def test_move_returns_a_new_tuple(self):
        point = (1, 2)
        moved = move(point, 3, 3)
        self.assertEqual(moved, (4, 5))
        self.assertEqual(point, (1, 2))

    def test_swap_axes(self):
        self.assertEqual(swap_axes((1, 2)), (2, 1))

    def test_min_max(self):
        self.assertEqual(min_max([4, 9, 1]), (1, 9))

    def test_first_and_rest(self):
        self.assertEqual(first_and_rest([1, 2, 3]), (1, [2, 3]))
        self.assertEqual(first_and_rest([1]), (1, []))

    def test_first_and_rest_of_nothing_fails(self):
        with self.assertRaises(ValueError):
            first_and_rest([])

    def test_tuples_work_as_dictionary_keys(self):
        self.assertEqual(visit_counts([(1, 1), (1, 1), (2, 2)]), {(1, 1): 2, (2, 2): 1})

    def test_tuples_compare_item_by_item(self):
        self.assertTrue((1, 5) < (2, 0))
        self.assertTrue((1, 5) < (1, 6))


class RouteTest(unittest.TestCase):
    STOPS = [Stop("A", 3, 4), Stop("B", 0, 1), Stop("C", 6, 8)]

    def test_nearest(self):
        self.assertEqual(nearest(ORIGIN, self.STOPS).name, "B")

    def test_nearest_of_nothing(self):
        with self.assertRaises(ValueError):
            nearest(ORIGIN, [])

    def test_route_length(self):
        self.assertAlmostEqual(route_length(ORIGIN, self.STOPS[:1]), 5.0)
        self.assertAlmostEqual(route_length(ORIGIN, [Stop("A", 3, 4), Stop("B", 6, 8)]), 10.0)

    def test_empty_route_has_no_length(self):
        self.assertEqual(route_length(ORIGIN, []), 0.0)

    def test_bounding_box(self):
        self.assertEqual(bounding_box([(3, 4), (1, 9), (7, 2)]), ((1, 2), (7, 9)))

    def test_named_items_and_positions_agree(self):
        stop = Stop("A", 3, 4)
        self.assertEqual((stop.name, stop.x, stop.y), tuple(stop))


if __name__ == "__main__":
    unittest.main()
