import unittest

from solution import Cart, Priority, Task


class SolutionTest(unittest.TestCase):
    def test_priority_ordering(self):
        self.assertLess(Priority.LOW, Priority.HIGH)
        self.assertEqual(sorted([Priority.HIGH, Priority.LOW, Priority.MEDIUM]), [Priority.LOW, Priority.MEDIUM, Priority.HIGH])

    def test_priority_compared_with_a_number_is_not_supported(self):
        with self.assertRaises(TypeError):
            Priority.LOW < 5

    def test_tasks_sort_highest_first_then_by_title(self):
        tasks = [Task("write", Priority.LOW), Task("deploy", Priority.HIGH), Task("alpha", Priority.HIGH), Task("test")]
        self.assertEqual([t.title for t in sorted(tasks)], ["alpha", "deploy", "test", "write"])

    def test_cart_adds_up(self):
        cart = Cart()
        cart.add("pen")
        cart.add("pen", 2)
        cart.add("ink")
        self.assertEqual(cart.items, {"pen": 3, "ink": 1})
        self.assertEqual(cart.total_items(), 4)

    def test_cart_rejects_zero_and_missing(self):
        cart = Cart()
        with self.assertRaises(ValueError):
            cart.add("pen", 0)
        with self.assertRaises(KeyError):
            cart.remove("ghost")

    def test_carts_do_not_share_items(self):
        a, b = Cart(), Cart()
        a.add("x")
        self.assertEqual(b.items, {})


if __name__ == "__main__":
    unittest.main()
