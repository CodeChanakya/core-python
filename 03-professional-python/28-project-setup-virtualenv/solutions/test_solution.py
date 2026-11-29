import unittest

from solution import merge_requirements, newest, pin_all


class SolutionTest(unittest.TestCase):
    def test_newest_compares_numbers(self):
        self.assertEqual(newest(["1.9", "1.10", "1.2"]), "1.10")
        self.assertIsNone(newest([]))

    def test_pin_all(self):
        text = "b>=2\na\nc==1\n"
        self.assertEqual(pin_all(text, {"a": "1.4", "b": "2.5"}), "a==1.4\nb==2.5\nc==1\n")

    def test_pin_all_with_nothing_installed_changes_only_the_layout(self):
        self.assertEqual(pin_all("b>=2\na\n", {}), "a\nb>=2\n")

    def test_merge(self):
        self.assertEqual(merge_requirements("a==1\nb==1\n", "b==2\nc\n"), "a==1\nb==2\nc\n")


if __name__ == "__main__":
    unittest.main()
