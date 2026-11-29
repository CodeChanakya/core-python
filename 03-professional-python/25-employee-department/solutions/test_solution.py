import unittest

from company import Department, DuplicateEmployeeError, Employee
from solution import merge_departments, salary_report, top_earners


def sample():
    return Department("D", [Employee("A", "x", 100), Employee("B", "x", 300), Employee("C", "x", 200)])


class SolutionTest(unittest.TestCase):
    def test_top_earners(self):
        self.assertEqual([e.name for e in top_earners(sample(), 2)], ["B", "C"])
        self.assertEqual(len(top_earners(sample(), 10)), 3)

    def test_report(self):
        lines = salary_report(sample())
        self.assertTrue(lines[0].startswith("B"))
        self.assertTrue(lines[-1].startswith("total"))
        self.assertTrue(lines[-1].endswith("600"))

    def test_merge(self):
        one = Department("One", [Employee("A", "x", 1)])
        two = Department("Two", [Employee("B", "x", 2)])
        merged = merge_departments(one, two, "All")
        self.assertEqual(len(merged), 2)
        self.assertEqual((len(one), len(two)), (1, 1))
        self.assertIs(merged.find("A"), one.find("A"))

    def test_merge_clash(self):
        one = Department("One", [Employee("A", "x", 1)])
        two = Department("Two", [Employee("A", "x", 2)])
        with self.assertRaises(DuplicateEmployeeError):
            merge_departments(one, two, "All")


if __name__ == "__main__":
    unittest.main()
