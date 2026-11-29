import tempfile
import unittest
from pathlib import Path

from solution import copy_without_blank_lines, count_words, last_lines


class SolutionTest(unittest.TestCase):
    def setUp(self):
        self._folder = tempfile.TemporaryDirectory()
        self.addCleanup(self._folder.cleanup)
        self.folder = Path(self._folder.name)

    def test_count_words(self):
        path = self.folder / "a.txt"
        path.write_text("one two\n\nthree  four five\n", encoding="utf-8")
        self.assertEqual(count_words(path), 5)

    def test_count_words_of_an_empty_file(self):
        path = self.folder / "a.txt"
        path.write_text("", encoding="utf-8")
        self.assertEqual(count_words(path), 0)

    def test_copy_without_blank_lines(self):
        source, target = self.folder / "a.txt", self.folder / "b.txt"
        source.write_text("a\n\n  \nb\n", encoding="utf-8")
        self.assertEqual(copy_without_blank_lines(source, target), 2)
        self.assertEqual(target.read_text(encoding="utf-8"), "a\nb\n")

    def test_last_lines(self):
        path = self.folder / "a.txt"
        path.write_text("1\n2\n3\n4\n", encoding="utf-8")
        self.assertEqual(last_lines(path, 2), ["3", "4"])
        self.assertEqual(last_lines(path, 10), ["1", "2", "3", "4"])
        self.assertEqual(last_lines(path, 0), [])


if __name__ == "__main__":
    unittest.main()
