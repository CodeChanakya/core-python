import unittest

import phonebook as pb


def sample():
    book = pb.new_book()
    pb.add_contact(book, "Asha", "111", "Pune")
    pb.add_contact(book, "Bilal", "222", "Delhi")
    pb.add_contact(book, "Chitra", "333", "Pune")
    return book


class BasicsTest(unittest.TestCase):
    def test_add_and_find(self):
        self.assertEqual(pb.find(sample(), "Asha"), "111")

    def test_find_missing_gives_none(self):
        self.assertIsNone(pb.find(sample(), "Zara"))

    def test_default_city(self):
        book = pb.new_book()
        pb.add_contact(book, "Dev", "444")
        self.assertEqual(book["Dev"]["city"], "Unknown")

    def test_adding_the_same_name_twice_is_refused(self):
        book = sample()
        with self.assertRaises(KeyError):
            pb.add_contact(book, "Asha", "999")
        self.assertEqual(pb.find(book, "Asha"), "111")

    def test_names_are_case_sensitive(self):
        self.assertIsNone(pb.find(sample(), "asha"))

    def test_update_number(self):
        book = sample()
        pb.update_number(book, "Asha", "000")
        self.assertEqual(pb.find(book, "Asha"), "000")

    def test_update_missing_contact(self):
        with self.assertRaises(KeyError):
            pb.update_number(sample(), "Zara", "000")


class EditTest(unittest.TestCase):
    def test_rename_keeps_the_details(self):
        book = sample()
        pb.rename(book, "Asha", "Ashanti")
        self.assertNotIn("Asha", book)
        self.assertEqual(book["Ashanti"], {"number": "111", "city": "Pune"})

    def test_rename_to_an_existing_name_is_refused(self):
        with self.assertRaises(KeyError):
            pb.rename(sample(), "Asha", "Bilal")

    def test_rename_a_missing_name(self):
        with self.assertRaises(KeyError):
            pb.rename(sample(), "Zara", "Zoya")

    def test_remove_returns_the_contact(self):
        book = sample()
        self.assertEqual(pb.remove(book, "Bilal")["number"], "222")
        self.assertEqual(len(book), 2)

    def test_remove_missing_returns_none(self):
        self.assertIsNone(pb.remove(sample(), "Zara"))


class QueryTest(unittest.TestCase):
    def test_search_ignores_case_and_sorts(self):
        self.assertEqual(pb.search(sample(), "A"), ["Asha", "Bilal", "Chitra"])
        self.assertEqual(pb.search(sample(), "chi"), ["Chitra"])

    def test_search_with_no_match(self):
        self.assertEqual(pb.search(sample(), "xyz"), [])

    def test_by_city(self):
        self.assertEqual(pb.by_city(sample()), {"Pune": ["Asha", "Chitra"], "Delhi": ["Bilal"]})

    def test_letter_counts(self):
        book = sample()
        pb.add_contact(book, "Anil", "444")
        self.assertEqual(pb.letter_counts(book), {"A": 2, "B": 1, "C": 1})

    def test_merge_second_wins_and_inputs_are_unchanged(self):
        first = {"A": 1, "B": 2}
        second = {"B": 9, "C": 3}
        self.assertEqual(pb.merge(first, second), {"A": 1, "B": 9, "C": 3})
        self.assertEqual(first, {"A": 1, "B": 2})

    def test_numbers_only(self):
        self.assertEqual(pb.numbers_only(sample()), {"Asha": "111", "Bilal": "222", "Chitra": "333"})


if __name__ == "__main__":
    unittest.main()
