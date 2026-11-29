import unittest

from solution import age_in_months, build_aligned_card, build_card_with_hobby


class SolutionTest(unittest.TestCase):
    def test_hobby_line_is_added_before_the_last_border(self):
        card = build_card_with_hobby("A", 1, "B", "C", "D", "chess").split("\n")
        self.assertEqual(card[-2], "Hobby    : chess")
        self.assertEqual(len(card), 10)

    def test_age_in_months(self):
        self.assertEqual(age_in_months(29), 348)
        self.assertEqual(age_in_months(0), 0)

    def test_colons_line_up_for_labels_of_any_length(self):
        card = build_aligned_card([("Name", "Priya"), ("Favourite editor", "VS Code")])
        colons = {line.index(":") for line in card.split("\n") if ":" in line}
        self.assertEqual(len(colons), 1)

    def test_aligned_card_keeps_the_values(self):
        card = build_aligned_card([("Name", "Priya")])
        self.assertIn("Priya", card)


if __name__ == "__main__":
    unittest.main()
