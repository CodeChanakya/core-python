import json
import unittest

from solution import flatten, group_rows, pretty


class SolutionTest(unittest.TestCase):
    def test_pretty(self):
        self.assertEqual(pretty('{"b":1,"a":[1,2]}'), '{\n  "a": [\n    1,\n    2\n  ],\n  "b": 1\n}')
        self.assertEqual(pretty("[]"), "[]")
        self.assertIn("é", pretty('{"n":"é"}'))

    def test_pretty_rejects_bad_json(self):
        for bad in ["", "{'a': 1}", "[1,", "nope"]:
            with self.assertRaises(ValueError):
                pretty(bad)
        self.assertTrue(issubclass(json.JSONDecodeError, ValueError))

    def test_group_rows(self):
        rows = [{"c": "x", "n": 1}, {"c": "y", "n": 2}, {"c": "x", "n": 3}]
        self.assertEqual(group_rows(rows, "c"), {"x": [rows[0], rows[2]], "y": [rows[1]]})
        self.assertEqual(group_rows([], "c"), {})

    def test_group_rows_missing_column(self):
        with self.assertRaises(KeyError):
            group_rows([{"a": 1}], "b")

    def test_flatten(self):
        self.assertEqual(flatten({"a": {"b": 1, "c": {"d": 2}}, "e": 3}), {"a.b": 1, "a.c.d": 2, "e": 3})
        self.assertEqual(flatten({"a": {"b": 1}}, "_"), {"a_b": 1})
        self.assertEqual(flatten({}), {})

    def test_flatten_keeps_lists_whole(self):
        self.assertEqual(flatten({"a": [1, 2]}), {"a": [1, 2]})


if __name__ == "__main__":
    unittest.main()
