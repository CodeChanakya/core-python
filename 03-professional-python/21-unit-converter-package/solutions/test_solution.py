import unittest

from solution import best_unit, convert_all, same_group, try_convert


class SolutionTest(unittest.TestCase):
    def test_convert_all(self):
        self.assertEqual(convert_all(1, "km", ["m", "cm"]), {"m": 1000, "cm": 100000})

    def test_best_unit(self):
        self.assertEqual(best_unit(2500), ("km", 2.5))
        self.assertEqual(best_unit(3), ("m", 3))
        self.assertEqual(best_unit(0.02), ("cm", 2))

    def test_try_convert_returns_none_instead_of_raising(self):
        self.assertIsNone(try_convert(1, "m", "kg"))
        self.assertIsNone(try_convert(-300, "c", "f"))
        self.assertEqual(try_convert(1, "km", "m"), 1000)

    def test_same_group(self):
        self.assertTrue(same_group("km", "MILE"))
        self.assertFalse(same_group("km", "kg"))


if __name__ == "__main__":
    unittest.main()
