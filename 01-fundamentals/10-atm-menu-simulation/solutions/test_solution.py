import unittest

from solution import ask_number, mini_statement, notes_for


class SolutionTest(unittest.TestCase):
    def test_notes_for(self):
        self.assertEqual(notes_for(1200), 12)
        self.assertEqual(notes_for(500, step=500), 1)

    def test_notes_for_refuses_other_amounts(self):
        with self.assertRaises(ValueError):
            notes_for(150)

    def test_mini_statement_newest_first(self):
        self.assertEqual(mini_statement(["a", "b", "c", "d"]), "d\nc\nb")

    def test_mini_statement_short_history(self):
        self.assertEqual(mini_statement(["a"]), "a")
        self.assertEqual(mini_statement([]), "")

    def test_ask_number_succeeds_on_the_second_try(self):
        answers = iter(["x", "7"])
        self.assertEqual(ask_number(lambda prompt: next(answers)), 7)

    def test_ask_number_gives_up(self):
        self.assertIsNone(ask_number(lambda prompt: "nope", tries=2))


if __name__ == "__main__":
    unittest.main()
