import json
import tempfile
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path

import converter as c

HEADER = "id,name,email,age,city,joined\n"
GOOD = "1,Alice,alice@example.com,34,Paris,2024-01-15\n"


def row(**changes):
    values = {"id": "1", "name": "Alice", "email": "a@b.co", "age": "30", "city": "Paris", "joined": "2024-01-15"}
    values.update(changes)
    return values


class FromRowTest(unittest.TestCase):
    def test_good_row(self):
        customer = c.from_row(row())
        self.assertEqual(customer, c.Customer(1, "Alice", "a@b.co", 30, "Paris", date(2024, 1, 15)))

    def test_spaces_are_trimmed(self):
        self.assertEqual(c.from_row(row(name="  Alice ", age=" 30 ")).age, 30)

    def test_every_kind_of_bad_value(self):
        cases = [({"id": ""}, "id is missing"), ({"id": "x"}, "not a whole number"), ({"name": " "}, "name is missing"),
                 ({"email": "no-at"}, "needs an @"), ({"email": "a@b"}, "needs an @"), ({"email": "a b@c.d"}, "needs an @"),
                 ({"age": "x"}, "age"), ({"age": "3.5"}, "age"), ({"age": "-1"}, "outside"), ({"age": "121"}, "outside"),
                 ({"city": ""}, "city is missing"), ({"joined": "2024-13-01"}, "not a date"),
                 ({"joined": "15/01/2024"}, "not a date"), ({"joined": "20240115"}, "not a date")]
        for change, text in cases:
            with self.assertRaisesRegex(ValueError, text, msg=str(change)):
                c.from_row(row(**change))

    def test_age_limits_are_allowed(self):
        self.assertEqual(c.from_row(row(age="0")).age, 0)
        self.assertEqual(c.from_row(row(age="120")).age, 120)

    def test_missing_and_extra_columns(self):
        short = row()
        short["joined"] = None
        with self.assertRaisesRegex(ValueError, "missing columns: joined"):
            c.from_row(short)
        long = row()
        long[None] = ["extra"]
        with self.assertRaisesRegex(ValueError, "too many"):
            c.from_row(long)


class ParseCsvTest(unittest.TestCase):
    def test_good_and_bad_rows(self):
        text = HEADER + GOOD + "2,Bob,bad-email,20,Rome,2024-01-01\n3,Cy,cy@x.io,22,Oslo,2024-02-02\n"
        good, rejects = c.parse_csv(text)
        self.assertEqual([x.id for x in good], [1, 3])
        self.assertEqual([number for number, _ in rejects], [2])

    def test_duplicate_id_is_rejected_on_the_second_row(self):
        good, rejects = c.parse_csv(HEADER + GOOD + GOOD.replace("Alice", "Other"))
        self.assertEqual((len(good), good[0].name), (1, "Alice"))
        self.assertEqual(rejects, [(2, "id 1 appeared before")])

    def test_quotes_commas_and_accents(self):
        text = HEADER + '1,"Smith, ""Jo"" Álvaro",j@x.io,30,Zürich,2024-01-01\n'
        self.assertEqual(c.parse_csv(text)[0][0].name, 'Smith, "Jo" Álvaro')

    def test_a_name_with_a_line_break(self):
        text = HEADER + '1,"Two\nLines",j@x.io,30,Rome,2024-01-01\n'
        self.assertEqual(c.parse_csv(text)[0][0].name, "Two\nLines")

    def test_short_row(self):
        good, rejects = c.parse_csv(HEADER + "5,Only Name\n")
        self.assertEqual(good, [])
        self.assertIn("missing columns", rejects[0][1])

    def test_header_problems(self):
        with self.assertRaisesRegex(ValueError, "header is missing: age"):
            c.parse_csv("id,name,email,city,joined\n")
        with self.assertRaises(ValueError):
            c.parse_csv("")

    def test_only_a_header_gives_nothing(self):
        self.assertEqual(c.parse_csv(HEADER), ([], []))

    def test_other_delimiter(self):
        good, _ = c.parse_csv(HEADER.replace(",", ";") + GOOD.replace(",", ";"), delimiter=";")
        self.assertEqual(good[0].city, "Paris")

    def test_values_are_text_until_converted(self):
        import csv
        import io
        rows = list(csv.DictReader(io.StringIO(HEADER + GOOD)))
        self.assertEqual(rows[0]["age"], "34")
        self.assertEqual(rows[0]["age"] + rows[0]["age"], "3434")


class JsonTest(unittest.TestCase):
    def setUp(self):
        self.customers, _ = c.parse_csv(HEADER + GOOD + "2,José,jose@x.io,41,Madrid,2022-06-30\n")

    def test_round_trip(self):
        self.assertEqual(c.customers_from_json(c.customers_to_json(self.customers)), self.customers)

    def test_output_is_stable_and_keeps_accents(self):
        text = c.customers_to_json(self.customers)
        self.assertEqual(text, c.customers_to_json(self.customers))
        self.assertIn("José", text)
        self.assertLess(text.index('"age"'), text.index('"city"'))

    def test_dates_are_saved_as_text(self):
        self.assertEqual(json.loads(c.customers_to_json(self.customers))[0]["joined"], "2024-01-15")

    def test_empty_list(self):
        self.assertEqual(c.customers_to_json([]), "[]")
        self.assertEqual(c.customers_from_json("[]"), [])

    def test_broken_json_is_a_value_error_with_a_position(self):
        with self.assertRaises(json.JSONDecodeError) as caught:
            c.customers_from_json("{'a': 1}")
        self.assertEqual((caught.exception.lineno, caught.exception.colno), (1, 2))
        self.assertIsInstance(caught.exception, ValueError)

    def test_wrong_structure(self):
        with self.assertRaisesRegex(ValueError, "expected a list"):
            c.customers_from_json('{"id": 1}')
        with self.assertRaisesRegex(ValueError, "item 1 is not an object"):
            c.customers_from_json("[1]")
        with self.assertRaisesRegex(ValueError, "item 2: age"):
            c.customers_from_json(json.dumps([row(), row(id="2", age="x")]))

    def test_null_values_are_rejected_not_turned_into_text(self):
        with self.assertRaisesRegex(ValueError, "name is missing"):
            c.customers_from_json(json.dumps([row(name=None)]))

    def test_numbers_may_be_numbers_in_json(self):
        record = self.customers[0].to_record()
        self.assertIsInstance(record["age"], int)
        self.assertEqual(c.customers_from_json(json.dumps([record]))[0].age, 34)


class JsonQuirksTest(unittest.TestCase):
    def test_plain_dumps_cannot_save_a_date(self):
        with self.assertRaises(TypeError):
            json.dumps({"d": date(2026, 3, 2)})

    def test_default_hook(self):
        data = {"d": date(2026, 3, 2), "p": Decimal("19.99"), "s": {"b", "a"}}
        self.assertEqual(json.loads(c.dump_any(data)), {"d": "2026-03-02", "p": "19.99", "s": ["a", "b"]})

    def test_hook_still_refuses_unknown_types(self):
        with self.assertRaisesRegex(TypeError, "cannot save a object"):
            c.dump_any({"x": object()})

    def test_round_trip_changes(self):
        self.assertEqual(c.round_trip({1: "a"}), {"1": "a"})
        self.assertEqual(c.round_trip((1, 2)), [1, 2])
        self.assertEqual(c.round_trip([None, True, 1.5]), [None, True, 1.5])

    def test_float_trap_that_decimal_avoids(self):
        self.assertNotEqual(0.1 + 0.2, 0.3)
        self.assertEqual(Decimal("0.1") + Decimal("0.2"), Decimal("0.3"))


class CsvWriteTest(unittest.TestCase):
    def test_quoting_only_when_needed(self):
        who = c.Customer(1, 'Smith, "Jo"', "j@x.io", 40, "Rome", date(2024, 1, 1))
        plain = c.Customer(2, "Ann", "a@x.io", 30, "Oslo", date(2024, 1, 2))
        lines = c.customers_to_csv([who, plain]).splitlines()
        self.assertEqual(lines[0], "id,name,email,age,city,joined")
        self.assertEqual(lines[1], '1,"Smith, ""Jo""",j@x.io,40,Rome,2024-01-01')
        self.assertEqual(lines[2], "2,Ann,a@x.io,30,Oslo,2024-01-02")
        self.assertEqual(c.parse_csv(c.customers_to_csv([who, plain]))[0], [who, plain])

    def test_empty_list_still_has_a_header(self):
        self.assertEqual(c.customers_to_csv([]), "id,name,email,age,city,joined\n")


class FileTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def test_csv_to_json_to_csv(self):
        source = self.folder / "a.csv"
        source.write_text(HEADER + GOOD + "bad row\n", encoding="utf-8")
        count, rejects = c.convert_file(source, self.folder / "a.json")
        self.assertEqual((count, len(rejects)), (1, 1))
        self.assertEqual(c.convert_file(self.folder / "a.json", self.folder / "b.csv"), (1, []))
        self.assertEqual(c.parse_csv((self.folder / "b.csv").read_text(encoding="utf-8")), c.parse_csv(HEADER + GOOD))

    def test_excel_marker_is_handled(self):
        source = self.folder / "x.csv"
        source.write_bytes(b"\xef\xbb\xbf" + (HEADER + GOOD).encode("utf-8"))
        self.assertEqual(c.convert_file(source, self.folder / "x.json")[0], 1)

    def test_marker_breaks_a_plain_utf8_read(self):
        text = (b"\xef\xbb\xbf" + (HEADER + GOOD).encode("utf-8")).decode("utf-8")
        with self.assertRaisesRegex(ValueError, "header is missing: id"):
            c.parse_csv(text)

    def test_unknown_suffixes(self):
        with self.assertRaises(ValueError):
            c.convert_file(self.folder / "a.csv", self.folder / "a.txt")
        with self.assertRaises(ValueError):
            c.convert_file(self.folder / "a.json", self.folder / "a.json")

    def test_missing_source(self):
        with self.assertRaises(FileNotFoundError):
            c.convert_file(self.folder / "missing.csv", self.folder / "out.json")


class QuestionsTest(unittest.TestCase):
    def test_city_counts_and_average(self):
        good, _ = c.parse_csv(HEADER + GOOD + "2,B,b@x.io,25,Paris,2024-01-01\n3,C,c@x.io,30,Oslo,2024-01-01\n")
        self.assertEqual(c.by_city(good), {"Oslo": 1, "Paris": 2})
        self.assertEqual(c.average_age(good), 29.7)
        self.assertIsNone(c.average_age([]))
        self.assertEqual(c.by_city([]), {})


if __name__ == "__main__":
    unittest.main()
