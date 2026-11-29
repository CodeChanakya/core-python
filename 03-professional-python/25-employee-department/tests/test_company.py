import unittest

from company import (Company, Department, DuplicateEmployeeError, Employee,
                     EmployeeNotFoundError)


class EmployeeTest(unittest.TestCase):
    def test_fields(self):
        e = Employee(" Asha ", "developer", 90000)
        self.assertEqual((e.name, e.role, e.salary), ("Asha", "developer", 90000))

    def test_bad_values(self):
        with self.assertRaises(ValueError):
            Employee("", "x", 100)
        with self.assertRaises(ValueError):
            Employee("A", "x", 0)

    def test_raise(self):
        e = Employee("A", "x", 1000)
        self.assertEqual(e.give_raise(10), 1100)

    def test_raise_rounds_down(self):
        self.assertEqual(Employee("A", "x", 999).give_raise(10), 1098)

    def test_negative_raise_is_refused(self):
        with self.assertRaises(ValueError):
            Employee("A", "x", 1000).give_raise(-1)

    def test_str_and_repr(self):
        e = Employee("Asha", "developer", 90000)
        self.assertEqual(str(e), "Asha (developer, 90,000)")
        self.assertEqual(repr(e), "Employee('Asha', 'developer', 90000)")


class DepartmentTest(unittest.TestCase):
    def make(self):
        return Department("Eng", [Employee("A", "dev", 100), Employee("B", "dev", 300), Employee("C", "qa", 200)])

    def test_len_iter_contains(self):
        d = self.make()
        self.assertEqual(len(d), 3)
        self.assertEqual([e.name for e in d], ["A", "B", "C"])
        self.assertIn("B", d)
        self.assertNotIn("Z", d)

    def test_payroll_and_average(self):
        d = self.make()
        self.assertEqual(d.payroll(), 600)
        self.assertEqual(d.average_salary(), 200)

    def test_average_of_an_empty_department(self):
        with self.assertRaises(ValueError):
            Department("Empty").average_salary()

    def test_highest_paid(self):
        self.assertEqual(self.make().highest_paid().name, "B")
        self.assertIsNone(Department("Empty").highest_paid())

    def test_highest_paid_tie_goes_to_the_first(self):
        d = Department("T", [Employee("A", "x", 5), Employee("B", "x", 5)])
        self.assertEqual(d.highest_paid().name, "A")

    def test_duplicate_name_refused(self):
        d = self.make()
        with self.assertRaises(DuplicateEmployeeError):
            d.add(Employee("A", "other", 1))
        self.assertEqual(len(d), 3)

    def test_find_and_not_found(self):
        d = self.make()
        self.assertEqual(d.find("C").role, "qa")
        with self.assertRaises(EmployeeNotFoundError):
            d.find("Z")

    def test_not_found_is_also_a_lookup_error(self):
        self.assertTrue(issubclass(EmployeeNotFoundError, LookupError))

    def test_remove_returns_the_same_object(self):
        d = self.make()
        original = d.find("A")
        self.assertIs(d.remove("A"), original)
        self.assertEqual(len(d), 2)

    def test_by_role_is_sorted(self):
        self.assertEqual(self.make().by_role(), {"dev": ["A", "B"], "qa": ["C"]})

    def test_group_raise(self):
        d = self.make()
        self.assertEqual(d.give_everyone_a_raise(10), 60)
        self.assertEqual(d.payroll(), 660)

    def test_two_departments_do_not_share_people(self):
        a, b = Department("A"), Department("B")
        a.add(Employee("X", "x", 1))
        self.assertEqual(len(b), 0)

    def test_str(self):
        self.assertEqual(str(self.make()), "Eng (3 people, payroll 600)")


class CompanyTest(unittest.TestCase):
    def make(self):
        company = Company("Acme")
        company.add_department(Department("Eng", [Employee("A", "dev", 100), Employee("B", "dev", 200)]))
        company.add_department(Department("Sales", [Employee("C", "mgr", 300)]))
        return company

    def test_totals(self):
        company = self.make()
        self.assertEqual((company.headcount(), company.total_payroll()), (3, 600))

    def test_department_lookup(self):
        company = self.make()
        self.assertEqual(company.department("Eng").name, "Eng")
        with self.assertRaises(LookupError):
            company.department("Legal")

    def test_duplicate_department(self):
        with self.assertRaises(ValueError):
            self.make().add_department(Department("Eng"))

    def test_transfer_moves_the_same_object(self):
        company = self.make()
        person = company.department("Eng").find("A")
        company.transfer("A", "Eng", "Sales")
        self.assertIs(company.department("Sales").find("A"), person)
        self.assertNotIn("A", company.department("Eng"))

    def test_transfer_keeps_headcount_and_payroll(self):
        company = self.make()
        company.transfer("A", "Eng", "Sales")
        self.assertEqual((company.headcount(), company.total_payroll()), (3, 600))

    def test_a_clashing_transfer_puts_the_person_back(self):
        company = self.make()
        company.department("Sales").add(Employee("A", "other", 5))
        with self.assertRaises(DuplicateEmployeeError):
            company.transfer("A", "Eng", "Sales")
        self.assertIn("A", company.department("Eng"))
        self.assertEqual(company.headcount(), 4)

    def test_transfer_of_an_unknown_person(self):
        with self.assertRaises(EmployeeNotFoundError):
            self.make().transfer("Z", "Eng", "Sales")

    def test_department_names_are_sorted(self):
        self.assertEqual(self.make().department_names(), ["Eng", "Sales"])


if __name__ == "__main__":
    unittest.main()
