import unittest

from profile_card import WIDTH, build_card


def sample_card():
    return build_card("Priya Nair", 29, "Pune", "QA engineer", "Python")


class CardShapeTest(unittest.TestCase):
    def test_has_nine_lines(self):
        self.assertEqual(len(sample_card().split("\n")), 9)

    def test_top_middle_and_bottom_borders_are_the_same_width(self):
        lines = sample_card().split("\n")
        for index in (0, 2, 8):
            self.assertEqual(lines[index], "=" * WIDTH)

    def test_no_trailing_newline(self):
        self.assertFalse(sample_card().endswith("\n"))

    def test_labels_line_up_on_the_colon(self):
        lines = sample_card().split("\n")
        colons = {line.index(":") for line in lines[3:8]}
        self.assertEqual(colons, {9})


class CardContentTest(unittest.TestCase):
    def test_facts_appear_after_their_labels(self):
        lines = sample_card().split("\n")
        self.assertEqual(lines[3], "Name     : Priya Nair")
        self.assertEqual(lines[4], "Age      : 29")
        self.assertEqual(lines[5], "City     : Pune")
        self.assertEqual(lines[6], "Role     : QA engineer")
        self.assertEqual(lines[7], "Learning : Python")

    def test_a_number_and_the_same_number_as_text_give_the_same_card(self):
        as_number = build_card("A", 30, "B", "C", "D")
        as_text = build_card("A", "30", "B", "C", "D")
        self.assertEqual(as_number, as_text)

    def test_other_values_are_used_as_given(self):
        card = build_card("Sam", 41, "Leeds", "Chef", "Baking")
        self.assertIn("Name     : Sam", card)
        self.assertIn("Learning : Baking", card)


if __name__ == "__main__":
    unittest.main()
