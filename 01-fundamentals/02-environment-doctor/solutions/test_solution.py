import unittest

from env_doctor import Check
from solution import check_all_modules, check_encoding, summary_line


class SolutionTest(unittest.TestCase):
    def test_utf8_spellings(self):
        for spelling in ("utf-8", "UTF-8", "utf8"):
            self.assertTrue(check_encoding(spelling).ok, spelling)

    def test_other_encodings_fail_with_advice(self):
        check = check_encoding("cp1252")
        self.assertFalse(check.ok)
        self.assertIn("PYTHONUTF8", check.advice)

    def test_missing_modules_are_listed(self):
        missing = check_all_modules(["json", "no_such_one", "math", "also_missing"])
        self.assertEqual(missing, ["no_such_one", "also_missing"])

    def test_nothing_missing(self):
        self.assertEqual(check_all_modules(["json", "math"]), [])

    def test_summary_line(self):
        checks = [Check("a", True, ""), Check("b", False, ""), Check("c", True, "")]
        self.assertEqual(summary_line(checks), "2/3 ok")


if __name__ == "__main__":
    unittest.main()
