import unittest

from solution import bump, parse_entry_points, python_ok


class SolutionTest(unittest.TestCase):
    def test_bump(self):
        self.assertEqual([bump("1.4.7", p) for p in ("patch", "minor", "major")], ["1.4.8", "1.5.0", "2.0.0"])
        self.assertEqual(bump("1.9.9", "patch"), "1.9.10")
        self.assertEqual(bump(" 0.0.0 ", "minor"), "0.1.0")

    def test_bump_rejects(self):
        for version in ["1.2", "1.2.3rc1", "x", ""]:
            with self.assertRaises(ValueError, msg=version):
                bump(version, "patch")
        with self.assertRaises(ValueError):
            bump("1.2.3", "build")

    def test_entry_points(self):
        data = {"project": {"scripts": {"b-tool": "pkg.cli:run", "a-tool": "pkg:main"}}}
        self.assertEqual(parse_entry_points(data), [("a-tool", "pkg", "main"), ("b-tool", "pkg.cli", "run")])
        self.assertEqual(parse_entry_points({}), [])
        self.assertEqual(parse_entry_points({"project": {}}), [])

    def test_bad_entry_points(self):
        for target in ["pkg.cli", "pkg:", ":main", "pkg:a b", "1pkg:main"]:
            with self.assertRaises(ValueError, msg=target):
                parse_entry_points({"project": {"scripts": {"t": target}}})

    def test_python_ok(self):
        self.assertTrue(python_ok(">=3.12", (3, 13)))
        self.assertTrue(python_ok(">=3.12", (3, 12, 4)))
        self.assertFalse(python_ok(">=3.12", (3, 11)))
        self.assertTrue(python_ok(">=3.12, <4", (3, 12)))
        self.assertFalse(python_ok(">=3.12,<3.13", (3, 13)))
        self.assertFalse(python_ok(">3", (3, 0)))
        self.assertTrue(python_ok("<=3.12", (3, 12, 9)))

    def test_python_ok_rejects(self):
        for spec in ["", "3.12", "~=3.12", ">=x"]:
            with self.assertRaises(ValueError, msg=spec):
                python_ok(spec, (3, 12))


if __name__ == "__main__":
    unittest.main()
