"""Three classes that work together: Employee, Department and Company."""


class DuplicateEmployeeError(ValueError):
    """A department already has someone with that name."""


class EmployeeNotFoundError(LookupError):
    """No employee with that name."""


class Employee:
    """One person. Salary is a whole number of rupees per month, so there are no rounding problems."""

    def __init__(self, name, role, salary):
        if not name.strip():
            raise ValueError("an employee needs a name")
        if salary <= 0:
            raise ValueError("salary must be more than zero")
        self.name = name.strip()
        self.role = role
        self.salary = int(salary)

    def give_raise(self, percent):
        """Raise the salary by a percentage, rounded down to a whole rupee. Returns the new salary."""
        if percent < 0:
            raise ValueError("a raise cannot be negative")
        self.salary = self.salary * (100 + percent) // 100
        return self.salary

    def __str__(self):
        return f"{self.name} ({self.role}, {self.salary:,})"

    def __repr__(self):
        return f"Employee({self.name!r}, {self.role!r}, {self.salary})"


class Department:
    """A named group of Employee objects. The department HAS employees; it is not an employee itself."""

    def __init__(self, name, employees=None):
        self.name = name
        self._employees = []                   # a new list for every department
        for employee in employees or []:       # `or []` replaces None with an empty list
            self.add(employee)

    # ----- behaving like a collection -----
    def __len__(self):
        """What len(department) returns."""
        return len(self._employees)

    def __iter__(self):
        """Lets you write `for person in department`."""
        return iter(self._employees)

    def __contains__(self, name):
        """Lets you write `"Asha" in department`."""
        return any(e.name == name for e in self._employees)

    # ----- managing the people -----
    def add(self, employee):
        """Add a person. Names must be unique inside the department."""
        if employee.name in self:              # uses __contains__ above
            raise DuplicateEmployeeError(f"{employee.name} is already in {self.name}")
        self._employees.append(employee)

    def find(self, name):
        """The Employee with that name, or EmployeeNotFoundError."""
        for employee in self._employees:
            if employee.name == name:
                return employee
        raise EmployeeNotFoundError(f"{name} is not in {self.name}")

    def remove(self, name):
        """Take a person out and return them (the object itself, not a copy)."""
        employee = self.find(name)
        self._employees.remove(employee)
        return employee

    # ----- questions about the group -----
    def payroll(self):
        """The total monthly salary of everyone."""
        return sum(e.salary for e in self._employees)

    def average_salary(self):
        """The mean salary, rounded to 2 places. An empty department has none."""
        if not self._employees:
            raise ValueError(f"{self.name} has no employees")
        return round(self.payroll() / len(self._employees), 2)

    def highest_paid(self):
        """The best paid person, or None for an empty department. The first one wins a tie."""
        best = None
        for employee in self._employees:
            if best is None or employee.salary > best.salary:
                best = employee
        return best

    def by_role(self):
        """{role: [names]} with the roles in alphabetical order."""
        groups = {}
        for employee in self._employees:
            groups.setdefault(employee.role, []).append(employee.name)
        return dict(sorted(groups.items()))

    def give_everyone_a_raise(self, percent):
        """Raise every salary. Returns the extra monthly cost to the company."""
        before = self.payroll()
        for employee in self._employees:
            employee.give_raise(percent)
        return self.payroll() - before

    def __str__(self):
        people = "person" if len(self) == 1 else "people"
        return f"{self.name} ({len(self)} {people}, payroll {self.payroll():,})"


class Company:
    """A named set of departments."""

    def __init__(self, name):
        self.name = name
        self._departments = {}

    def add_department(self, department):
        if department.name in self._departments:
            raise ValueError(f"there is already a department called {department.name}")
        self._departments[department.name] = department
        return department

    def department(self, name):
        try:
            return self._departments[name]
        except KeyError:
            raise LookupError(f"no department called {name}") from None    # hide the KeyError, show ours

    def transfer(self, name, from_department, to_department):
        """Move a person between departments. The SAME object moves; nothing is copied.
        If the new department already has that name, the person goes back and the error is raised."""
        source, target = self.department(from_department), self.department(to_department)
        employee = source.remove(name)
        try:
            target.add(employee)
        except DuplicateEmployeeError:
            source.add(employee)               # put them back, so a failed transfer loses nobody
            raise

    def headcount(self):
        return sum(len(d) for d in self._departments.values())

    def total_payroll(self):
        return sum(d.payroll() for d in self._departments.values())

    def department_names(self):
        return sorted(self._departments)
