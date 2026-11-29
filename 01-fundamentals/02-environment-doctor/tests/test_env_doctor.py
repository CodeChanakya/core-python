import unittest

from env_doctor import check_module, check_version, format_report, run_checks


def everything_exists(name):
    return object()  # any value that is not None means "found"


def nothing_exists(name):
    return None


class VersionTest(unittest.TestCase):
    def test_the_minimum_itself_passes(self):
        self.assertTrue(check_version((3, 12, 0)).ok)

    def test_a_newer_version_passes(self):
        self.assertTrue(check_version((3, 13, 1)).ok)

    def test_an_older_version_fails_with_advice(self):
        check = check_version((3, 9, 7))
        self.assertFalse(check.ok)
        self.assertIn("3.9", check.advice)

    def test_version_two_digit_minor_is_compared_as_a_number(self):
        # As text, "3.9" would be bigger than "3.12". As numbers it is smaller.
        self.assertFalse(check_version((3, 9, 0)).ok)
        self.assertTrue(check_version((3, 20, 0)).ok)


class ModuleTest(unittest.TestCase):
    def test_found_module(self):
        self.assertTrue(check_module("pip", "x", everything_exists).ok)

    def test_missing_module_carries_the_advice(self):
        check = check_module("pip", "run ensurepip", nothing_exists)
        self.assertFalse(check.ok)
        self.assertEqual(check.advice, "run ensurepip")

    def test_a_real_standard_library_module_is_found(self):
        self.assertTrue(check_module("json", "x").ok)

    def test_a_module_that_does_not_exist_is_not_found(self):
        self.assertFalse(check_module("no_such_module_xyz", "x").ok)


class ReportTest(unittest.TestCase):
    def test_healthy_report(self):
        lines = format_report(run_checks((3, 13, 0), everything_exists))
        self.assertEqual(lines[-1], "All 3 checks passed. Python is ready.")
        self.assertTrue(all(line.startswith("[ok  ]") for line in lines[:-1]))

    def test_unhealthy_report_shows_advice_under_the_failure(self):
        lines = format_report(run_checks((3, 8, 0), nothing_exists))
        self.assertEqual(lines[0], "[FAIL] Python 3.12 or newer")
        self.assertTrue(lines[1].startswith("       -> You have 3.8"))
        self.assertEqual(lines[-1], "0 of 3 checks passed. Fix the lines marked FAIL.")

    def test_one_failure_is_counted(self):
        def only_pip_missing(name):
            return None if name == "pip" else object()
        lines = format_report(run_checks((3, 12, 0), only_pip_missing))
        self.assertEqual(lines[-1], "2 of 3 checks passed. Fix the lines marked FAIL.")


if __name__ == "__main__":
    unittest.main()
