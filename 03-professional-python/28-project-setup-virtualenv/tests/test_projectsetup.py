import tempfile
import unittest
from pathlib import Path

import projectsetup as ps
from projectsetup import Requirement


class NamesAndVersionsTest(unittest.TestCase):
    def test_names_are_normalised(self):
        for text in ("Flask_SQLAlchemy", "flask-sqlalchemy", "FLASK.SQLALCHEMY", "flask__sqlalchemy"):
            self.assertEqual(ps.normalise_name(text), "flask-sqlalchemy", text)

    def test_version_tuple(self):
        self.assertEqual(ps.version_tuple("1.10.2"), (1, 10, 2))

    def test_numbers_compare_as_numbers(self):
        self.assertLess(ps.version_tuple("1.9"), ps.version_tuple("1.10"))
        self.assertGreater("1.9", "1.10")                       # the text comparison is the trap

    def test_a_version_with_letters_is_refused(self):
        for bad in ("1.0rc1", "x", "", "1..2"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                ps.version_tuple(bad)


class ParseTest(unittest.TestCase):
    def test_a_pinned_line(self):
        self.assertEqual(ps.parse_line("requests==2.31.0"), Requirement("requests", "==", "2.31.0"))

    def test_spaces_and_inline_comments(self):
        self.assertEqual(ps.parse_line("  Rich >= 13.0   # nice output"), Requirement("rich", ">=", "13.0"))

    def test_a_name_with_no_version(self):
        self.assertEqual(ps.parse_line("rich"), Requirement("rich", None, None))

    def test_blank_and_comment_lines_are_skipped(self):
        self.assertIsNone(ps.parse_line(""))
        self.assertIsNone(ps.parse_line("   "))
        self.assertIsNone(ps.parse_line("# a comment"))

    def test_bad_lines(self):
        for bad in ("requests=2", "requests>>2", "==2.0", "requests>=", "two words"):
            with self.assertRaises(ValueError, msg=bad):
                ps.parse_line(bad)

    def test_a_whole_file_reports_problems_and_continues(self):
        found, problems = ps.parse_text("a==1\n\nb>>2\nc\nA==2\n")
        self.assertEqual([r.name for r in found], ["a", "c"])
        self.assertEqual(len(problems), 2)
        self.assertTrue(problems[0].startswith("line 3"))
        self.assertIn("listed twice", problems[1])

    def test_unpinned_and_round_trip(self):
        found, _ = ps.parse_text("b>=2\na==1\nc\n")
        self.assertEqual(ps.unpinned(found), ["b", "c"])
        self.assertEqual(ps.to_text(found), "a==1\nb>=2\nc\n")
        self.assertEqual(ps.parse_text(ps.to_text(found))[0], sorted(found))

    def test_empty_text(self):
        self.assertEqual(ps.parse_text(""), ([], []))
        self.assertEqual(ps.to_text([]), "")


class SatisfiesTest(unittest.TestCase):
    def check(self, text, version):
        return ps.satisfies(ps.parse_line(text), version)

    def test_exact(self):
        self.assertTrue(self.check("a==1.2.0", "1.2"))            # 1.2 is 1.2.0
        self.assertFalse(self.check("a==1.2.0", "1.2.1"))

    def test_not_equal(self):
        self.assertTrue(self.check("a!=1.0", "1.1"))
        self.assertFalse(self.check("a!=1.0", "1.0.0"))

    def test_ranges(self):
        self.assertTrue(self.check("a>=1.10", "1.10"))
        self.assertTrue(self.check("a>=1.9", "1.10"))
        self.assertFalse(self.check("a>1.10", "1.10"))
        self.assertTrue(self.check("a<2", "1.99.9"))
        self.assertFalse(self.check("a<=1.0", "1.0.1"))

    def test_compatible_release(self):
        self.assertTrue(self.check("a~=1.4.2", "1.4.9"))
        self.assertFalse(self.check("a~=1.4.2", "1.5.0"))
        self.assertFalse(self.check("a~=1.4.2", "1.4.1"))
        self.assertTrue(self.check("a~=1.4", "1.9"))
        self.assertFalse(self.check("a~=1.4", "2.0"))

    def test_compatible_needs_two_parts(self):
        with self.assertRaises(ValueError):
            self.check("a~=1", "1.0")

    def test_no_version_accepts_anything(self):
        self.assertTrue(self.check("a", "0.0.1"))

    def test_check_installed(self):
        found, _ = ps.parse_text("a==1.0\nb>=2\nc\n")
        self.assertEqual(ps.check_installed(found, {"a": "1.0", "b": "2.5", "c": "9"}), ([], []))
        missing, wrong = ps.check_installed(found, {"a": "1.1", "b": "1.0"})
        self.assertEqual(missing, ["c"])
        self.assertEqual(wrong, ["a 1.1 does not meet ==1.0", "b 1.0 does not meet >=2"])


class EnvironmentTest(unittest.TestCase):
    """These tests create one real virtual environment (no pip, no network, a fraction of a second)."""

    @classmethod
    def setUpClass(cls):
        cls._folder = tempfile.TemporaryDirectory()
        cls.env = ps.create_venv(Path(cls._folder.name) / ".venv")

    @classmethod
    def tearDownClass(cls):
        cls._folder.cleanup()

    def test_it_is_a_venv(self):
        self.assertTrue(ps.is_venv(self.env))
        self.assertFalse(ps.is_venv(self.env.parent))

    def test_config_keys(self):
        config = ps.read_config(self.env)
        self.assertEqual(config["include-system-site-packages"], "false")
        self.assertIn("version", config)

    def test_its_own_python_exists(self):
        self.assertTrue(ps.python_in(self.env).exists())

    def test_creating_over_an_existing_one_is_refused(self):
        with self.assertRaises(FileExistsError):
            ps.create_venv(self.env)

    def test_python_path_for_each_system(self):
        self.assertEqual(ps.python_in("/p/.venv", windows=False), Path("/p/.venv/bin/python"))
        self.assertEqual(ps.python_in("/p/.venv", windows=True), Path("/p/.venv/Scripts/python.exe"))

    def test_in_virtualenv_compares_the_two_prefixes(self):
        self.assertFalse(ps.in_virtualenv("/usr", "/usr"))
        self.assertTrue(ps.in_virtualenv("/p/.venv", "/usr"))

    def test_activation_commands(self):
        self.assertEqual(ps.activation_command(".venv"), "source .venv/bin/activate")
        self.assertEqual(ps.activation_command(".venv", "powershell"), ".venv\\Scripts\\Activate.ps1")
        self.assertEqual(ps.activation_command(".venv", "cmd"), ".venv\\Scripts\\activate.bat")
        with self.assertRaises(ValueError):
            ps.activation_command(".venv", "tcsh")


class ScaffoldTest(unittest.TestCase):
    def setUp(self):
        self._folder = tempfile.TemporaryDirectory()
        self.addCleanup(self._folder.cleanup)
        self.root = Path(self._folder.name)

    def test_files_created(self):
        created = ps.create_project(self.root, "budget_app", "a==1\n")
        self.assertEqual(created, [".gitignore", "README.md", "requirements.txt",
                                   "src/budget_app/__init__.py", "tests/test_smoke.py"])
        self.assertEqual((self.root / "budget_app" / "requirements.txt").read_text(encoding="utf-8"), "a==1\n")

    def test_gitignore_keeps_the_environment_out_of_git(self):
        ps.create_project(self.root, "app")
        text = (self.root / "app" / ".gitignore").read_text(encoding="utf-8")
        self.assertIn(".venv/", text.splitlines())

    def test_bad_names(self):
        for bad in ("Budget", "my-app", "1app", "my app", ""):
            with self.assertRaises(ValueError, msg=repr(bad)):
                ps.create_project(self.root, bad)

    def test_a_non_empty_folder_is_not_overwritten(self):
        ps.create_project(self.root, "app")
        with self.assertRaises(FileExistsError):
            ps.create_project(self.root, "app")

    def test_an_empty_existing_folder_is_fine(self):
        (self.root / "app").mkdir()
        self.assertEqual(len(ps.create_project(self.root, "app")), 5)

    def test_the_generated_test_is_valid_python(self):
        ps.create_project(self.root, "app")
        source = (self.root / "app" / "tests" / "test_smoke.py").read_text(encoding="utf-8")
        compile(source, "test_smoke.py", "exec")


if __name__ == "__main__":
    unittest.main()
