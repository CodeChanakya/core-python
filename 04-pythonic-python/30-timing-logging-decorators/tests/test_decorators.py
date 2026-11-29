import unittest

import decorators as d


class TimedTest(unittest.TestCase):
    def test_reports_the_time_and_keeps_the_result(self):
        lines = []

        @d.timed(clock=d.FakeClock(0.5), report=lines.append)
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 5)
        self.assertEqual(lines, ["add took 0.50s"])

    def test_keyword_arguments_pass_through(self):
        @d.timed(clock=d.FakeClock(), report=lambda text: None)
        def power(base, exponent=2):
            return base ** exponent

        self.assertEqual(power(3, exponent=3), 27)

    def test_metadata_is_kept(self):
        @d.timed(clock=d.FakeClock(), report=lambda text: None)
        def documented():
            """My docstring."""

        self.assertEqual((documented.__name__, documented.__doc__), ("documented", "My docstring."))

    def test_the_original_is_reachable(self):
        @d.timed(clock=d.FakeClock(), report=lambda text: None)
        def f():
            return 1

        self.assertEqual(f.__wrapped__(), 1)

    def test_an_error_in_the_function_still_propagates(self):
        @d.timed(clock=d.FakeClock(), report=lambda text: None)
        def broken():
            raise KeyError("x")

        with self.assertRaises(KeyError):
            broken()


class LoggedTest(unittest.TestCase):
    def test_success_and_failure_are_recorded(self):
        log = []

        @d.logged(log)
        def divide(a, b):
            return a / b

        divide(10, 4)
        divide(a=9, b=3)
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)
        self.assertEqual(log, ["divide(10, 4) -> 2.5", "divide(a=9, b=3) -> 3.0",
                               "divide(1, 0) raised ZeroDivisionError: division by zero"])

    def test_two_functions_can_share_one_log(self):
        log = []

        @d.logged(log)
        def one():
            return 1

        @d.logged(log)
        def two():
            return 2

        one(), two()
        self.assertEqual(log, ["one() -> 1", "two() -> 2"])


class RetryTest(unittest.TestCase):
    def make_flaky(self, fail_times, error=ConnectionError):
        state = {"calls": 0}

        def function():
            state["calls"] += 1
            if state["calls"] <= fail_times:
                raise error("fail")
            return "ok"

        return function, state

    def test_succeeds_after_some_failures(self):
        function, state = self.make_flaky(2)
        self.assertEqual(d.retry(times=3)(function)(), "ok")
        self.assertEqual(state["calls"], 3)

    def test_gives_up_and_raises_the_last_error(self):
        function, state = self.make_flaky(10)
        with self.assertRaises(ConnectionError):
            d.retry(times=3)(function)()
        self.assertEqual(state["calls"], 3)

    def test_an_unlisted_error_is_not_retried(self):
        function, state = self.make_flaky(10, error=KeyError)
        with self.assertRaises(KeyError):
            d.retry(times=3, exceptions=(ConnectionError,))(function)()
        self.assertEqual(state["calls"], 1)

    def test_success_the_first_time_calls_once(self):
        function, state = self.make_flaky(0)
        d.retry(times=5)(function)()
        self.assertEqual(state["calls"], 1)

    def test_zero_attempts_is_refused(self):
        with self.assertRaises(ValueError):
            d.retry(times=0)

    def test_the_decorator_without_brackets_is_a_mistake(self):
        def add(a, b):
            return a + b

        with self.assertRaises(TypeError):         # @d.retry means d.retry(add): add is taken as `times`
            d.retry(add)


class CacheAndCountTest(unittest.TestCase):
    def test_memoize_runs_the_function_once_per_argument(self):
        @d.count_calls
        def square(n):
            return n * n

        fast = d.memoize(square)
        self.assertEqual([fast(3), fast(3), fast(4)], [9, 9, 16])
        self.assertEqual(square.calls, 2)

    def test_memoize_cache_is_visible(self):
        @d.memoize
        def double(n):
            return n * 2

        double(5)
        self.assertEqual(double.cache, {(5,): 10})

    def test_memoized_recursion_is_fast(self):
        @d.memoize
        def fib(n):
            return n if n < 2 else fib(n - 1) + fib(n - 2)

        self.assertEqual(fib(80), 23416728348467685)

    def test_two_memoized_functions_have_separate_caches(self):
        a = d.memoize(lambda n: n)
        b = d.memoize(lambda n: -n)
        a(1), b(1)
        self.assertNotEqual(a.cache, b.cache)

    def test_count_calls_starts_at_zero_and_counts(self):
        @d.count_calls
        def f():
            pass

        self.assertEqual(f.calls, 0)
        f(), f()
        self.assertEqual(f.calls, 2)


class ValidationAndStackingTest(unittest.TestCase):
    def test_positive_arguments(self):
        @d.positive_arguments
        def area(w, h):
            return w * h

        self.assertEqual(area(3, 4), 12)
        for bad in ((0, 4), (3, -1)):
            with self.assertRaises(ValueError):
                area(*bad)

    def test_text_arguments_are_not_checked(self):
        @d.positive_arguments
        def label(name, count):
            return f"{name}:{count}"

        self.assertEqual(label("x", 2), "x:2")

    def test_keyword_arguments_are_checked_too(self):
        @d.positive_arguments
        def f(a, b=1):
            return a + b

        with self.assertRaises(ValueError):
            f(1, b=-5)

    def test_order_of_stacked_decorators(self):
        log = []

        @d.logged(log)
        @d.positive_arguments
        def volume(a, b, c):
            return a * b * c

        self.assertEqual(volume(2, 3, 4), 24)
        with self.assertRaises(ValueError):
            volume(2, 0, 4)
        self.assertEqual(log[0], "volume(2, 3, 4) -> 24")
        self.assertIn("raised ValueError", log[1])

    def test_without_wraps_loses_the_name(self):
        @d.without_wraps
        def greet():
            """Hello."""

        self.assertEqual((greet.__name__, greet.__doc__), ("wrapper", None))


class FakeClockTest(unittest.TestCase):
    def test_it_steps(self):
        clock = d.FakeClock(2)
        self.assertEqual([clock(), clock(), clock()], [0.0, 2, 4])


if __name__ == "__main__":
    unittest.main()
