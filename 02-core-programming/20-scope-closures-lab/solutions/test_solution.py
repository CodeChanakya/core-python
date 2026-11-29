import unittest

from solution import make_accumulator, make_adders, once


class SolutionTest(unittest.TestCase):
    def test_accumulator(self):
        add = make_accumulator(10)
        self.assertEqual([add(1), add(5), add(-2)], [11, 16, 14])

    def test_accumulators_are_separate(self):
        a, b = make_accumulator(), make_accumulator()
        a(5)
        self.assertEqual(b(1), 1)

    def test_adders(self):
        adders = make_adders([1, 10, 100])
        self.assertEqual([f(5) for f in adders], [6, 15, 105])

    def test_no_numbers_no_adders(self):
        self.assertEqual(make_adders([]), [])

    def test_once_runs_a_single_time(self):
        calls = []
        setup = once(lambda: calls.append("ran") or "ready")
        self.assertEqual((setup(), setup(), setup()), ("ready", "ready", "ready"))
        self.assertEqual(calls, ["ran"])


if __name__ == "__main__":
    unittest.main()
