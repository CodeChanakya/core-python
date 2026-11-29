import unittest

from solution import call_log, limit_calls, repeat


class SolutionTest(unittest.TestCase):
    def test_call_log(self):
        @call_log
        def add(a, b=0):
            return a + b

        add(1, 2)
        add(5, b=1)
        self.assertEqual(add.history, [((1, 2), {}, 3), ((5,), {"b": 1}, 6)])

    def test_two_decorated_functions_have_separate_histories(self):
        @call_log
        def one():
            return 1

        @call_log
        def two():
            return 2

        one()
        self.assertEqual(two.history, [])

    def test_repeat(self):
        counter = {"n": 0}

        @repeat(3)
        def tick():
            counter["n"] += 1
            return counter["n"]

        self.assertEqual(tick(), [1, 2, 3])

    def test_limit_calls(self):
        @limit_calls(2)
        def f():
            return "ok"

        self.assertEqual((f(), f()), ("ok", "ok"))
        with self.assertRaisesRegex(RuntimeError, "only 2 times"):
            f()

    def test_limits_are_per_function(self):
        @limit_calls(1)
        def a():
            return "a"

        @limit_calls(1)
        def b():
            return "b"

        a()
        self.assertEqual(b(), "b")


if __name__ == "__main__":
    unittest.main()
