import unittest

from solution import Indent, changed_value, counted


class SolutionTest(unittest.TestCase):
    def test_indent(self):
        lines = []
        out = Indent(lines)
        out.add("top")
        with out:
            out.add("one")
            with out:
                out.add("two")
            out.add("back")
        out.add("end")
        self.assertEqual(lines, ["top", "    one", "        two", "    back", "end"])

    def test_indent_is_restored_after_an_error(self):
        out = Indent([])
        with self.assertRaises(ValueError):
            with out:
                raise ValueError("x")
        self.assertEqual(out.level, 0)

    def test_changed_value_restores_an_old_value(self):
        settings = {"mode": "fast"}
        with changed_value(settings, "mode", "safe"):
            self.assertEqual(settings["mode"], "safe")
        self.assertEqual(settings, {"mode": "fast"})

    def test_changed_value_removes_a_new_key(self):
        settings = {}
        with changed_value(settings, "debug", True):
            self.assertTrue(settings["debug"])
        self.assertEqual(settings, {})

    def test_changed_value_restores_after_an_error(self):
        settings = {"a": 1}
        with self.assertRaises(KeyError):
            with changed_value(settings, "a", 2):
                raise KeyError("x")
        self.assertEqual(settings, {"a": 1})

    def test_counted_nests(self):
        counter = {}
        with counted(counter, "jobs") as first:
            with counted(counter, "jobs") as second:
                self.assertEqual((first, second), (1, 2))
            self.assertEqual(counter["jobs"], 1)
        self.assertEqual(counter["jobs"], 0)


if __name__ == "__main__":
    unittest.main()
