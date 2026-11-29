import contextlib
import importlib.metadata
import io
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from shippable import project, versions, wheel
from shippable.versions import Version

EXAMPLE = Path(__file__).resolve().parent.parent / "example"
V = Version.parse


class VersionTest(unittest.TestCase):
    def test_parse_and_text(self):
        for text in ["0.0.0", "1.2.3", "10.20.30", "1.2.3a1", "1.2.3b2", "1.2.3rc10"]:
            self.assertEqual(str(V(text)), text)
        self.assertEqual(V(" 1.2.3 "), Version(1, 2, 3))

    def test_bad_versions(self):
        for text in ["", "1", "1.2", "1.2.3.4", "v1.2.3", "1.2.x", "1.2.3-rc1", "1.2.3rc", "-1.2.3", "1.2.3 beta"]:
            with self.assertRaises(ValueError, msg=text):
                V(text)

    def test_numbers_compare_as_numbers(self):
        self.assertTrue(V("1.10.0") > V("1.9.0"))
        self.assertTrue("1.10.0" < "1.9.0")
        self.assertTrue(V("2.0.0") > V("1.99.99"))
        self.assertTrue(V("0.0.10") > V("0.0.9"))

    def test_pre_releases_come_before_the_final(self):
        order = ["1.0.0a1", "1.0.0a2", "1.0.0b1", "1.0.0rc1", "1.0.0rc2", "1.0.0", "1.0.1a1", "1.0.1"]
        self.assertEqual([str(v) for v in sorted(map(V, reversed(order)))], order)

    def test_comparison_operators(self):
        self.assertTrue(V("1.0.0") <= V("1.0.0"))
        self.assertTrue(V("1.0.0") >= V("1.0.0rc1"))
        self.assertFalse(V("1.0.0") < V("1.0.0"))
        self.assertEqual(V("1.0.0"), V("1.0.0"))
        self.assertNotEqual(V("1.0.0"), V("1.0.0rc1"))
        self.assertEqual(max(map(V, ["1.2.3", "1.10.0", "1.9.9"])), V("1.10.0"))

    def test_comparing_with_something_else(self):
        self.assertFalse(V("1.0.0") == "1.0.0")
        with self.assertRaises(TypeError):
            V("1.0.0") < "1.0.1"

    def test_bump(self):
        v = V("1.4.7")
        self.assertEqual([str(v.bump(p)) for p in ("patch", "minor", "major")], ["1.4.8", "1.5.0", "2.0.0"])
        self.assertEqual(str(V("1.4.7rc2").bump("patch")), "1.4.8")
        with self.assertRaises(ValueError):
            v.bump("build")

    def test_versions_can_be_dictionary_keys(self):
        self.assertEqual({V("1.0.0"): "a"}[V("1.0.0")], "a")

    def test_python_requirements(self):
        cases = [(">=3.12", (3, 12), True), (">=3.12", (3, 13, 1), True), (">=3.12", (3, 11, 9), False),
                 (">=3.12,<4", (3, 13), True), (">=3.12,<3.13", (3, 13), False), ("==3.12", (3, 12, 5), True),
                 ("!=3.12", (3, 12, 5), False), (">3", (3, 0), False), (">=3, <4", (3, 9), True), ("<=3.12", (3, 12), True)]
        for spec, version, expected in cases:
            self.assertEqual(versions.satisfies(spec, version), expected, (spec, version))
        for bad in ["", "3.12", "~=3.12", ">=three", ">="]:
            with self.assertRaises(ValueError, msg=bad):
                versions.satisfies(bad, (3, 12))

    def test_works_with_the_real_version_info(self):
        self.assertTrue(versions.satisfies(">=3.0", sys.version_info))


class ProjectTest(unittest.TestCase):
    def test_names_are_normalised(self):
        self.assertEqual(project.normalize_name("Foo_Bar.baz--Qux"), "foo-bar-baz-qux")

    def test_the_example_is_valid(self):
        data = project.load_pyproject(EXAMPLE / "pyproject.toml")
        self.assertEqual(project.problems(data), [])
        self.assertEqual(data["project"]["scripts"], {"wordtools": "wordtools.cli:main"})
        self.assertEqual(project.source_packages(EXAMPLE), ["wordtools"])

    def test_toml_must_be_opened_in_binary_mode(self):
        import tomllib
        with open(EXAMPLE / "pyproject.toml", encoding="utf-8") as text_file:
            with self.assertRaises(TypeError):
                tomllib.load(text_file)

    def test_each_kind_of_problem(self):
        good = project.load_pyproject(EXAMPLE / "pyproject.toml")

        def changed(**project_changes):
            data = {"build-system": dict(good["build-system"]), "project": {**good["project"], **project_changes}}
            return project.problems(data)

        self.assertIn("project name 'bad name' is not valid", changed(name="bad name")[0])
        self.assertIn("1.2", changed(version="1.2")[0])
        self.assertIn("cannot read the requirement '>>3'", changed(**{"requires-python": ">>3"})[0])
        self.assertIn("cannot read '??'", changed(dependencies=["??"])[0])
        self.assertIn("must be a list", changed(dependencies="requests")[0])
        self.assertIn("extra 'dev'", changed(**{"optional-dependencies": {"dev": ["!!"]}})[0])
        self.assertIn("module:function", changed(scripts={"x": "no_colon"})[0])
        self.assertEqual(changed(dependencies=["requests>=2", "rich"]), [])

    def test_missing_pieces(self):
        self.assertEqual(project.problems({}), ["[build-system] needs requires = [...]", "[build-system] needs build-backend",
                                               "there is no [project] table"])
        no_version = {"build-system": {"requires": ["x"], "build-backend": "y"}, "project": {"name": "a", "requires-python": ">=3.12"}}
        self.assertEqual(project.problems(no_version), ["version is missing"])
        no_python = {"build-system": {"requires": ["x"], "build-backend": "y"}, "project": {"name": "a", "version": "1.0.0"}}
        self.assertEqual(project.problems(no_python), ["requires-python is missing"])

    def test_requirements(self):
        one = project.parse_requirement("Requests[security, socks] >= 2.31, < 3 ; python_version >= '3.8'")
        self.assertEqual((one.name, one.extras, one.spec, one.marker),
                         ("requests", ("security", "socks"), ">=2.31,<3", "python_version >= '3.8'"))
        plain = project.parse_requirement("rich")
        self.assertEqual((plain.name, plain.extras, plain.spec, plain.marker), ("rich", (), "", ""))
        for bad in ["", "??", ">=1", "a b c"]:
            with self.assertRaises(ValueError, msg=bad):
                project.parse_requirement(bad)

    def test_versions_agree_in_the_example(self):
        self.assertEqual(project.check_versions(EXAMPLE), [])

    def test_a_version_in_one_place_only_is_caught(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "p"
            shutil.copytree(EXAMPLE, copy)
            text = (copy / "pyproject.toml").read_text(encoding="utf-8")
            (copy / "pyproject.toml").write_text(text.replace('version = "0.3.0"', 'version = "0.4.0"'), encoding="utf-8")
            self.assertEqual(project.check_versions(copy), ["pyproject.toml says 0.4.0 but wordtools/__init__.py says 0.3.0"])
            (copy / "src" / "wordtools" / "__init__.py").write_text('"""no version here"""\n', encoding="utf-8")
            self.assertEqual(project.check_versions(copy), ["wordtools/__init__.py has no __version__"])

    def test_no_src_folder(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(project.source_packages(folder), [])


class WheelCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.wheel = wheel.build_wheel(EXAMPLE, self.folder / "dist")

    def rewrite(self, change):
        """Copy the wheel, letting `change(name, content)` return new content (or None to drop the file)."""
        target = self.folder / "changed.whl"
        with zipfile.ZipFile(self.wheel) as source, zipfile.ZipFile(target, "w") as out:
            for item in source.infolist():
                content = change(item.filename, source.read(item.filename))
                if content is not None:
                    out.writestr(item, content)
        return target


class BuildTest(WheelCase):
    def test_file_name(self):
        self.assertEqual(self.wheel.name, "wordtools-0.3.0-py3-none-any.whl")
        self.assertEqual(wheel.wheel_filename("My-Cool.Package", "1.0.0rc1"), "my_cool_package-1.0.0rc1-py3-none-any.whl")

    def test_contents(self):
        self.assertEqual(wheel.wheel_files(self.wheel), [
            "wordtools-0.3.0.dist-info/METADATA", "wordtools-0.3.0.dist-info/RECORD", "wordtools-0.3.0.dist-info/WHEEL",
            "wordtools-0.3.0.dist-info/entry_points.txt", "wordtools/__init__.py", "wordtools/__main__.py",
            "wordtools/cli.py", "wordtools/core.py"])

    def test_tests_and_cache_files_are_not_shipped(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "p"
            shutil.copytree(EXAMPLE, copy)
            (copy / "src" / "wordtools" / "__pycache__").mkdir()
            (copy / "src" / "wordtools" / "__pycache__" / "core.cpython-312.pyc").write_bytes(b"x")
            (copy / "src" / "wordtools" / "stale.pyc").write_bytes(b"x")
            self.assertEqual(wheel.wheel_files(wheel.build_wheel(copy, Path(folder) / "d")), wheel.wheel_files(self.wheel))

    def test_metadata(self):
        meta = wheel.metadata_of(self.wheel)
        self.assertEqual((meta["Name"], meta["Version"], meta["Requires-Python"]), ("wordtools", "0.3.0", ">=3.12"))
        self.assertEqual(meta["Provides-Extra"], "dev")
        self.assertEqual(meta["Requires-Dist"], 'pytest>=8; extra == "dev"')
        self.assertEqual(meta["Author"], "CodeChanakya")
        with zipfile.ZipFile(self.wheel) as archive:
            self.assertIn("# wordtools", archive.read("wordtools-0.3.0.dist-info/METADATA").decode("utf-8"))

    def test_entry_points_and_wheel_file(self):
        with zipfile.ZipFile(self.wheel) as archive:
            self.assertEqual(archive.read("wordtools-0.3.0.dist-info/entry_points.txt").decode(),
                             "[console_scripts]\nwordtools = wordtools.cli:main\n")
            self.assertIn("Tag: py3-none-any", archive.read("wordtools-0.3.0.dist-info/WHEEL").decode())

    def test_record_rows(self):
        self.assertEqual(wheel.record_line("a.py", b""), ["a.py", "sha256=47DEQpj8HBSa-_TImW-5JCeuQeRkm5NMpJWZG3hSuFU", "0"])
        row = wheel.record_line("x.py", b"print(1)\n")
        self.assertEqual((row[0], row[2]), ("x.py", "9"))
        self.assertNotIn("=", row[1][len("sha256="):])

    def test_builds_are_repeatable(self):
        again = wheel.build_wheel(EXAMPLE, self.folder / "again")
        self.assertEqual(self.wheel.read_bytes(), again.read_bytes())

    def test_a_valid_wheel_verifies(self):
        self.assertEqual(wheel.verify_wheel(self.wheel), [])

    def test_a_project_with_problems_is_not_built(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "p"
            shutil.copytree(EXAMPLE, copy)
            text = (copy / "pyproject.toml").read_text(encoding="utf-8")
            (copy / "pyproject.toml").write_text(text.replace('version = "0.3.0"', 'version = "latest"'), encoding="utf-8")
            with self.assertRaisesRegex(wheel.PackagingError, "latest"):
                wheel.build_wheel(copy, Path(folder) / "d")
            self.assertFalse((Path(folder) / "d").exists())

    def test_missing_pieces(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(wheel.PackagingError, "no pyproject.toml"):
                wheel.build_wheel(folder, Path(folder) / "d")
            copy = Path(folder) / "p"
            shutil.copytree(EXAMPLE, copy)
            shutil.rmtree(copy / "src")
            with self.assertRaisesRegex(wheel.PackagingError, "no package found"):
                wheel.build_wheel(copy, Path(folder) / "d")


class VerifyTest(WheelCase):
    def test_changed_content(self):
        changed = self.rewrite(lambda n, c: c.replace(b"lower()", b"upper()") if n == "wordtools/core.py" else c)
        self.assertEqual(wheel.verify_wheel(changed), ["wordtools/core.py does not match its recorded hash or size"])

    def test_missing_file(self):
        changed = self.rewrite(lambda n, c: None if n == "wordtools/cli.py" else c)
        self.assertEqual(wheel.verify_wheel(changed), ["wordtools/cli.py is listed in RECORD but missing from the wheel"])

    def test_extra_file(self):
        changed = self.rewrite(lambda n, c: c)
        with zipfile.ZipFile(changed, "a") as archive:
            archive.writestr("wordtools/extra.py", "print('hi')")
        self.assertEqual(wheel.verify_wheel(changed), ["wordtools/extra.py is in the wheel but not in RECORD"])

    def test_no_record(self):
        changed = self.rewrite(lambda n, c: None if n.endswith("RECORD") else c)
        with self.assertRaisesRegex(wheel.PackagingError, "RECORD"):
            wheel.verify_wheel(changed)

    def test_tampered_wheels_are_not_installed(self):
        changed = self.rewrite(lambda n, c: b"" if n == "wordtools/core.py" else c)
        with self.assertRaisesRegex(wheel.PackagingError, "refusing to install"):
            wheel.install_wheel(changed, self.folder / "site")
        self.assertFalse((self.folder / "site").exists())

    def test_metadata_of_a_wheel_without_it(self):
        changed = self.rewrite(lambda n, c: None if n.endswith("METADATA") else c)
        with self.assertRaises(StopIteration):
            wheel.metadata_of(changed)


class InstallTest(WheelCase):
    def setUp(self):
        super().setUp()
        self.site = self.folder / "site-packages"

    def test_install_and_list(self):
        names = wheel.install_wheel(self.wheel, self.site)
        self.assertEqual(names, wheel.wheel_files(self.wheel))
        self.assertTrue((self.site / "wordtools" / "core.py").is_file())
        self.assertEqual(wheel.installed(self.site), {"wordtools": "0.3.0"})
        self.assertEqual(wheel.installed(self.folder / "nowhere"), {})

    def test_installing_again_overwrites(self):
        wheel.install_wheel(self.wheel, self.site)
        wheel.install_wheel(self.wheel, self.site)
        self.assertEqual(wheel.installed(self.site), {"wordtools": "0.3.0"})

    def test_import_and_use(self):
        wheel.install_wheel(self.wheel, self.site)
        with wheel.imported_from(self.site):
            import wordtools
            self.assertEqual(wordtools.__version__, "0.3.0")
            self.assertEqual(wordtools.count_words("b a b"), [("b", 2), ("a", 1)])
            self.assertEqual(wordtools.slugify("Hello, World!"), "hello-world")
            self.assertEqual(Path(wordtools.__file__).resolve().parent, (self.site / "wordtools").resolve())

    def test_nothing_stays_importable_afterwards(self):
        wheel.install_wheel(self.wheel, self.site)
        with wheel.imported_from(self.site):
            import wordtools  # noqa: F401
        self.assertNotIn("wordtools", sys.modules)
        self.assertNotIn(str(self.site.resolve()), sys.path)
        with self.assertRaises(ModuleNotFoundError):
            import wordtools  # noqa: F811

    def test_metadata_and_command_are_discoverable(self):
        wheel.install_wheel(self.wheel, self.site)
        with wheel.imported_from(self.site):
            self.assertEqual(importlib.metadata.version("wordtools"), "0.3.0")
            (command,) = importlib.metadata.entry_points(group="console_scripts", name="wordtools")
            self.assertEqual(command.value, "wordtools.cli:main")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = command.load()(["the", "cat", "and", "the", "hat", "--top", "2"])
            self.assertEqual((code, out.getvalue()), (0, "the 2\nand 1\n"))

    def test_the_command_prints_its_version(self):
        wheel.install_wheel(self.wheel, self.site)
        with wheel.imported_from(self.site):
            from wordtools import cli
            out = io.StringIO()
            with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as stopped:
                cli.main(["--version"])
            self.assertEqual((stopped.exception.code, out.getvalue()), (0, "wordtools 0.3.0\n"))

    def test_uninstall_removes_everything_it_installed(self):
        (self.site).mkdir()
        (self.site / "other.txt").write_text("not ours", encoding="utf-8")
        wheel.install_wheel(self.wheel, self.site)
        self.assertEqual(wheel.uninstall(self.site, "wordtools"), len(wheel.wheel_files(self.wheel)) - 0)
        self.assertEqual(sorted(p.name for p in self.site.iterdir()), ["other.txt"])
        self.assertEqual(wheel.installed(self.site), {})

    def test_uninstall_accepts_other_spellings(self):
        wheel.install_wheel(self.wheel, self.site)
        self.assertGreater(wheel.uninstall(self.site, "WordTools"), 0)

    def test_uninstall_of_something_not_installed(self):
        self.site.mkdir()
        with self.assertRaisesRegex(wheel.PackagingError, "not installed"):
            wheel.uninstall(self.site, "wordtools")

    def test_unsafe_names_are_refused(self):
        for bad in ["../escaped.txt", "/etc/passwd", "a/../../b.txt", "c:/windows/x.txt", "a\\b.txt"]:
            evil = self.folder / "evil.whl"
            with zipfile.ZipFile(evil, "w") as archive:
                archive.writestr(bad, b"x")
                archive.writestr("e-1.0.0.dist-info/RECORD", ",".join(wheel.record_line(bad, b"x")) + "\ne-1.0.0.dist-info/RECORD,,\n")
            with self.assertRaisesRegex(wheel.PackagingError, "unsafe path", msg=bad):
                wheel.install_wheel(evil, self.site)
            self.assertFalse((self.folder / "escaped.txt").exists())


class ExampleTest(unittest.TestCase):
    def test_the_example_package_directly(self):
        with wheel.imported_from(EXAMPLE / "src"):
            import wordtools
            from wordtools.core import count_words, slugify, words
            self.assertEqual(words("Don't STOP, 3 times!"), ["don't", "stop", "3", "times"])
            self.assertEqual(count_words("b a b c a b"), [("b", 3), ("a", 2), ("c", 1)])
            self.assertEqual(count_words(""), [])
            self.assertEqual(slugify("  Hello,   World! "), "hello-world")
            self.assertEqual(slugify("!!!"), "")
            self.assertEqual(wordtools.__all__, ["count_words", "slugify", "words", "__version__"])

    def test_the_command_in_the_example(self):
        with wheel.imported_from(EXAMPLE / "src"):
            from wordtools import cli
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(cli.main(["a", "b", "a"]), 0)
                self.assertEqual(cli.main(["a b a", "-n", "1"]), 0)
            self.assertEqual(out.getvalue(), "a 2\nb 1\na 2\n")


if __name__ == "__main__":
    unittest.main()
