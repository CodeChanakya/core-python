import unittest

from solution import boxed, greet_many, shout


class SolutionTest(unittest.TestCase):
    def test_greet_many(self):
        self.assertEqual(greet_many(["A", "B"]), "Hello, A!\nHello, B!")

    def test_greet_many_in_hindi(self):
        self.assertEqual(greet_many(["A"], "hindi"), "Namaste, A!")

    def test_greet_nobody(self):
        self.assertEqual(greet_many([]), "")

    def test_boxed_has_a_border_on_every_side(self):
        lines = boxed("Hi").split("\n")
        self.assertEqual(lines, ["******", "* Hi *", "******"])

    def test_shout_adds_one_exclamation_mark(self):
        self.assertEqual(shout("hello"), "HELLO!")
        self.assertEqual(shout("hello!"), "HELLO!")


if __name__ == "__main__":
    unittest.main()
