import unittest

from solution import annual_net, raise_basic, swap, take_home_share


class SolutionTest(unittest.TestCase):
    def test_annual_net(self):
        self.assertEqual(annual_net(50_000, 5_000), 66_500 * 12)

    def test_swap(self):
        self.assertEqual(swap(1, 2), (2, 1))
        self.assertEqual(swap("a", "b"), ("b", "a"))

    def test_raise(self):
        self.assertEqual(raise_basic(50_000, 10), 55_000)
        self.assertEqual(raise_basic(50_000, 0), 50_000)

    def test_a_raise_does_not_change_the_caller_value(self):
        basic = 50_000
        raise_basic(basic, 10)
        self.assertEqual(basic, 50_000)

    def test_take_home_share(self):
        self.assertEqual(take_home_share(50_000, 5_000), 88)  # 66,500 of 75,000


if __name__ == "__main__":
    unittest.main()
