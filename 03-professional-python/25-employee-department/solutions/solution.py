"""Worked answers to exercises 2, 3 and 5."""
from company import Department, Employee


def top_earners(department, count):
    """Exercise 2: the `count` best paid employees, best first."""
    return sorted(department, key=lambda e: e.salary, reverse=True)[:count]


def salary_report(department):
    """Exercise 3: one line per person, best paid first, then a total line."""
    people = sorted(department, key=lambda e: (-e.salary, e.name))
    lines = [f"{e.name:<8}{e.salary:>10,}" for e in people]
    lines.append(f"{'total':<8}{department.payroll():>10,}")
    return lines


def merge_departments(first, second, new_name):
    """Exercise 5: a new Department holding the people of both. Raises DuplicateEmployeeError on a name clash.
    The two originals are left untouched, but the Employee objects are the same ones."""
    merged = Department(new_name)
    for employee in list(first) + list(second):
        merged.add(employee)
    return merged
