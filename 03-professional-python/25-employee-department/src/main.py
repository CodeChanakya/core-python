"""Builds a company of three departments and runs a quarter of changes."""
from company import (Company, Department, DuplicateEmployeeError, Employee,
                     EmployeeNotFoundError)


def main():
    acme = Company("Acme")
    engineering = acme.add_department(Department("Engineering", [
        Employee("Asha", "developer", 90_000),
        Employee("Bilal", "developer", 80_000),
        Employee("Chitra", "tester", 70_000),
    ]))
    sales = acme.add_department(Department("Sales"))
    sales.add(Employee("Dev", "manager", 85_000))
    sales.add(Employee("Esha", "executive", 50_000))
    acme.add_department(Department("HR", [Employee("Farid", "manager", 60_000)]))

    print("Departments:", acme.department_names())
    print("Headcount:", acme.headcount(), "| payroll:", f"{acme.total_payroll():,}")
    for name in acme.department_names():
        print("  ", acme.department(name))
    print()

    print("Looking inside Engineering")
    print("   people:", len(engineering), "| Asha in it?", "Asha" in engineering, "| Zed in it?", "Zed" in engineering)
    print("   names :", [person.name for person in engineering])
    print("   average salary:", engineering.average_salary())
    print("   highest paid  :", engineering.highest_paid())
    print("   by role       :", engineering.by_role())
    print("   repr          :", repr(engineering.find("Chitra")))
    print()

    print("A 10% raise for Engineering costs", f"{engineering.give_everyone_a_raise(10):,}", "a month more")
    print("   Asha now earns", f"{engineering.find('Asha').salary:,}")
    print()

    chitra = engineering.find("Chitra")
    acme.transfer("Chitra", "Engineering", "Sales")
    print("Chitra moved to Sales.")
    print("   Same object in the new place?", acme.department("Sales").find("Chitra") is chitra)
    print("   Engineering:", len(engineering), "| Sales:", len(acme.department("Sales")))
    print("   Company headcount is still", acme.headcount())
    print()

    print("Things that are refused:")
    try:
        acme.department("Sales").add(Employee("Dev", "intern", 10_000))
    except DuplicateEmployeeError as error:
        print("   duplicate :", error)
    try:
        engineering.find("Nobody")
    except EmployeeNotFoundError as error:
        print("   not found :", error)
    try:
        acme.department("Legal")
    except LookupError as error:
        print("   no such department:", error)
    acme.department("HR").add(Employee("Esha", "analyst", 40_000))      # a second Esha, in another department
    try:
        acme.transfer("Esha", "Sales", "HR")
    except DuplicateEmployeeError as error:
        print("   transfer clash:", error)
    print("   Esha is still in Sales:", "Esha" in acme.department("Sales"), "| headcount:", acme.headcount())
    print()

    empty = Department("Legal")
    print("An empty department:", empty, "| highest paid:", empty.highest_paid())


if __name__ == "__main__":
    main()
