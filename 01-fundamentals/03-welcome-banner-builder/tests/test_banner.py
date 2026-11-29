import unittest

from banner import countdown_line, greet, make_banner


class BannerTest(unittest.TestCase):
    def test_three_lines(self):
        self.assertEqual(len(make_banner("Hi").split("\n")), 3)

    def test_border_lines_have_the_requested_width(self):
        lines = make_banner("Hi", width=20).split("\n")
        self.assertEqual(lines[0], "*" * 20)
        self.assertEqual(lines[2], "*" * 20)

    def test_text_is_centred(self):
        middle = make_banner("Hi", width=10).split("\n")[1]
        self.assertEqual(middle, "    Hi    ")

    def test_a_long_text_widens_the_banner(self):
        text = "x" * 50
        lines = make_banner(text, width=10).split("\n")
        self.assertEqual(len(lines[0]), 54)
        self.assertIn(text, lines[1])

    def test_another_border_character(self):
        self.assertTrue(make_banner("Hi", border="#").startswith("#"))


class GreetTest(unittest.TestCase):
    def test_default_is_english(self):
        self.assertEqual(greet("Priya"), "Hello, Priya!")

    def test_known_languages(self):
        self.assertEqual(greet("Priya", "hindi"), "Namaste, Priya!")
        self.assertEqual(greet("Priya", "spanish"), "Hola, Priya!")

    def test_language_name_ignores_case(self):
        self.assertEqual(greet("Priya", "HINDI"), "Namaste, Priya!")

    def test_unknown_language_falls_back_to_english(self):
        self.assertEqual(greet("Priya", "klingon"), "Hello, Priya!")


class CountdownTest(unittest.TestCase):
    def test_three(self):
        self.assertEqual(countdown_line(3), "3 2 1 Go!")

    def test_zero_just_says_go(self):
        self.assertEqual(countdown_line(0), " Go!")

    def test_one(self):
        self.assertEqual(countdown_line(1), "1 Go!")


if __name__ == "__main__":
    unittest.main()
