import json
import tempfile
import unittest
from pathlib import Path

import expenses as ex


class FileTestCase(unittest.TestCase):
    """Gives each test its own empty folder, deleted afterwards, so no test touches real files."""

    def setUp(self):
        self._folder = tempfile.TemporaryDirectory()
        self.addCleanup(self._folder.cleanup)
        self.folder = Path(self._folder.name)
        self.csv = self.folder / "expenses.csv"


class MakeExpenseTest(unittest.TestCase):
    def test_a_good_expense(self):
        self.assertEqual(ex.make_expense("2026-03-02", " Food ", 250.456, "x"),
                         {"date": "2026-03-02", "category": "food", "amount": 250.46, "note": "x"})

    def test_bad_date(self):
        with self.assertRaises(ValueError):
            ex.make_expense("2026-02-30", "food", 5)

    def test_not_a_date_at_all(self):
        with self.assertRaises(ValueError):
            ex.make_expense("yesterday", "food", 5)

    def test_empty_category(self):
        with self.assertRaises(ValueError):
            ex.make_expense("2026-03-02", "  ", 5)

    def test_zero_or_negative_amount(self):
        for amount in (0, -1):
            with self.assertRaises(ValueError):
                ex.make_expense("2026-03-02", "food", amount)


class ReadWriteTest(FileTestCase):
    def test_round_trip(self):
        data = [ex.make_expense("2026-03-02", "food", 10, "a, b"),      # a comma inside a field
                ex.make_expense("2026-03-03", "travel", 20.5, 'say "hi"')]  # quotes inside a field
        ex.write_expenses(self.csv, data)
        good, problems = ex.read_expenses(self.csv)
        self.assertEqual(good, data)
        self.assertEqual(problems, [])

    def test_the_file_starts_with_a_header(self):
        ex.write_expenses(self.csv, [])
        self.assertEqual(self.csv.read_text(encoding="utf-8").splitlines(), ["date,category,amount,note"])

    def test_write_replaces_the_old_content(self):
        ex.write_expenses(self.csv, [ex.make_expense("2026-03-02", "food", 10)])
        ex.write_expenses(self.csv, [])
        self.assertEqual(ex.read_expenses(self.csv), ([], []))

    def test_append_creates_the_file_with_a_header(self):
        ex.append_expense(self.csv, ex.make_expense("2026-03-02", "food", 10))
        self.assertEqual(ex.count_lines(self.csv), 2)

    def test_append_keeps_old_lines_and_adds_one_header(self):
        ex.append_expense(self.csv, ex.make_expense("2026-03-02", "food", 10))
        ex.append_expense(self.csv, ex.make_expense("2026-03-03", "food", 20))
        self.assertEqual(ex.count_lines(self.csv), 3)

    def test_unicode_survives(self):
        data = [ex.make_expense("2026-03-02", "food", 10, "chai ☕ and café")]
        ex.write_expenses(self.csv, data)
        self.assertEqual(ex.read_expenses(self.csv)[0], data)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            ex.read_expenses(self.folder / "nope.csv")

    def test_read_or_empty(self):
        self.assertEqual(ex.read_or_empty(self.folder / "nope.csv"), ([], []))


class BadLinesTest(FileTestCase):
    def test_bad_lines_are_reported_with_their_numbers(self):
        self.csv.write_text("date,category,amount,note\n"
                            "2026-03-02,food,10,ok\n"
                            "2026-03-03,food,abc,bad amount\n"
                            "2026-13-01,food,5,bad month\n"
                            "2026-03-04,,5,no category\n", encoding="utf-8")
        good, problems = ex.read_expenses(self.csv)
        self.assertEqual(len(good), 1)
        self.assertEqual([p.split(":")[0] for p in problems], ["line 3", "line 4", "line 5"])

    def test_a_file_with_a_missing_column(self):
        self.csv.write_text("date,category\n2026-03-02,food\n", encoding="utf-8")
        good, problems = ex.read_expenses(self.csv)
        self.assertEqual(good, [])
        self.assertEqual(len(problems), 1)

    def test_an_empty_file_has_no_expenses(self):
        self.csv.write_text("", encoding="utf-8")
        self.assertEqual(ex.read_expenses(self.csv), ([], []))


class TotalsTest(FileTestCase):
    DATA = [ex.make_expense("2026-03-02", "food", 10.1), ex.make_expense("2026-03-09", "food", 20.2),
            ex.make_expense("2026-04-01", "rent", 100)]

    def test_by_category_is_sorted_and_rounded(self):
        self.assertEqual(ex.totals_by_category(self.DATA), {"food": 30.3, "rent": 100})

    def test_nothing_gives_an_empty_dict(self):
        self.assertEqual(ex.totals_by_category([]), {})

    def test_month_total(self):
        self.assertEqual(ex.month_total(self.DATA, "2026-03"), 30.3)
        self.assertEqual(ex.month_total(self.DATA, "2026-05"), 0)

    def test_summary_file_is_stable_text(self):
        path = self.folder / "s.json"
        ex.save_summary(path, self.DATA)
        text = path.read_text(encoding="utf-8")
        self.assertEqual(json.loads(text)["count"], 3)
        self.assertTrue(text.endswith("}\n"))
        self.assertLess(text.index('"by_category"'), text.index('"count"'))     # keys are sorted

    def test_summary_round_trip(self):
        path = self.folder / "s.json"
        written = ex.save_summary(path, self.DATA)
        self.assertEqual(ex.load_summary(path), written)


if __name__ == "__main__":
    unittest.main()
