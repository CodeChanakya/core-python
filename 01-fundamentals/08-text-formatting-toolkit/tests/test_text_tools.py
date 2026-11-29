import unittest

from text_tools import (clean_name, format_receipt, is_palindrome, mask_email,
                        slugify, word_count)


class SlugifyTest(unittest.TestCase):
    def test_punctuation_and_case(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_spaces_at_the_ends_and_in_a_row(self):
        self.assertEqual(slugify("  Python   3.12  "), "python-3-12")

    def test_already_a_slug(self):
        self.assertEqual(slugify("already-a-slug"), "already-a-slug")

    def test_only_punctuation_gives_nothing(self):
        self.assertEqual(slugify("?!?"), "")

    def test_empty(self):
        self.assertEqual(slugify(""), "")

    def test_apostrophe_breaks_the_word(self):
        self.assertEqual(slugify("What's New"), "what-s-new")


class MaskEmailTest(unittest.TestCase):
    def test_normal_email(self):
        self.assertEqual(mask_email("priya.nair@example.com"), "p***@example.com")

    def test_one_letter_name(self):
        self.assertEqual(mask_email("a@b.in"), "a***@b.in")

    def test_text_without_an_at_sign_is_returned_unchanged(self):
        self.assertEqual(mask_email("not-an-email"), "not-an-email")

    def test_nothing_before_the_at_sign(self):
        self.assertEqual(mask_email("@example.com"), "@example.com")


class CleanNameTest(unittest.TestCase):
    def test_mixed_case_and_extra_spaces(self):
        self.assertEqual(clean_name("  aSHA   verma "), "Asha Verma")

    def test_the_title_method_would_get_this_wrong(self):
        self.assertEqual("they're".title(), "They'Re")
        self.assertEqual(clean_name("they're"), "They're")

    def test_several_words(self):
        self.assertEqual(clean_name("MARY ANN smith"), "Mary Ann Smith")

    def test_empty_and_blank(self):
        self.assertEqual(clean_name(""), "")
        self.assertEqual(clean_name("   "), "")

    def test_single_letter(self):
        self.assertEqual(clean_name("a"), "A")


class WordCountTest(unittest.TestCase):
    def test_any_white_space_separates(self):
        self.assertEqual(word_count("  one  two\tthree\nfour "), 4)

    def test_empty(self):
        self.assertEqual(word_count(""), 0)

    def test_only_spaces(self):
        self.assertEqual(word_count("    "), 0)


class PalindromeTest(unittest.TestCase):
    def test_sentence(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_not_a_palindrome(self):
        self.assertFalse(is_palindrome("Python"))

    def test_empty_text_is_a_palindrome(self):
        self.assertTrue(is_palindrome(""))

    def test_digits_count(self):
        self.assertTrue(is_palindrome("12321"))
        self.assertFalse(is_palindrome("12345"))


class ReceiptTest(unittest.TestCase):
    ITEMS = [("Notebook", 3, 4_500), ("Pen", 10, 1_250)]

    def test_one_line_per_item_plus_rule_and_total(self):
        self.assertEqual(len(format_receipt(self.ITEMS)), 4)

    def test_every_line_has_the_same_width(self):
        widths = {len(line) for line in format_receipt(self.ITEMS)}
        self.assertEqual(widths, {34})

    def test_amounts_are_right_aligned(self):
        lines = format_receipt(self.ITEMS)
        self.assertTrue(lines[0].endswith("135.00"))
        self.assertTrue(lines[1].endswith("125.00"))

    def test_total(self):
        self.assertTrue(format_receipt(self.ITEMS)[-1].endswith("260.00"))

    def test_a_custom_width(self):
        self.assertEqual({len(line) for line in format_receipt(self.ITEMS, width=40)}, {40})

    def test_no_items_still_has_a_total_of_zero(self):
        lines = format_receipt([])
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[-1].endswith("0.00"))


if __name__ == "__main__":
    unittest.main()
