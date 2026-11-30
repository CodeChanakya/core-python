"""The rules. The repository only stores; everything that says what is allowed is here."""
from collections import defaultdict
from dataclasses import replace
from datetime import date, timedelta

from .dates import anniversary_in, tenure
from .errors import AlreadyTerminated, DuplicateEmail, HasReports, InvalidEmployee
from .models import Employee

CHANGEABLE = {"name", "email", "department", "title", "salary_cents", "manager_id"}


class EmployeeService:
    def __init__(self, repository, today=date.today):
        self.repo = repository
        self.today = today                          # a function, so a test can say what day it is

    # ---- create ----------------------------------------------------------------------------------
    def hire(self, name, email, department, title, salary_cents, hired=None, manager_id=None):
        today = self.today()
        hired = hired or today
        if hired > today:
            raise InvalidEmployee(f"hire date {hired} is in the future")
        email = email.strip().lower() if isinstance(email, str) else email
        employee = Employee(None, name.strip() if isinstance(name, str) else name, email, department, title, salary_cents, hired, manager_id)
        self._check_email_free(email)
        if manager_id is not None and not self.repo.get(manager_id).active:
            raise InvalidEmployee("the manager has left the company")
        return self.repo.add(employee)

    def _check_email_free(self, email, ignore_id=None):
        for other in self.repo.all():
            if other.email == email and other.id != ignore_id:
                raise DuplicateEmail(email)

    # ---- read ------------------------------------------------------------------------------------
    def get(self, employee_id):
        return self.repo.get(employee_id)

    def search(self, department=None, name_contains=None, active_only=True):
        found = []
        for employee in self.repo.all():
            if active_only and not employee.active:
                continue
            if department is not None and employee.department.lower() != department.lower():
                continue
            if name_contains is not None and name_contains.lower() not in employee.name.lower():
                continue
            found.append(employee)
        return sorted(found, key=lambda employee: (employee.name.lower(), employee.id))

    def direct_reports(self, employee_id, active_only=True):
        self.repo.get(employee_id)
        return sorted((e for e in self.repo.all() if e.manager_id == employee_id and (e.active or not active_only)),
                      key=lambda employee: (employee.name.lower(), employee.id))

    # ---- update ----------------------------------------------------------------------------------
    def update(self, employee_id, **changes):
        employee = self.repo.get(employee_id)
        unknown = set(changes) - CHANGEABLE
        if unknown:
            raise InvalidEmployee(f"cannot change: {', '.join(sorted(unknown))}")
        if not employee.active:
            raise InvalidEmployee("an employee who has left cannot be changed")
        if "email" in changes and isinstance(changes["email"], str):
            changes["email"] = changes["email"].strip().lower()
            self._check_email_free(changes["email"], ignore_id=employee_id)
        if "manager_id" in changes and changes["manager_id"] is not None:
            self._check_manager(employee_id, changes["manager_id"])
        return self.repo.save(replace(employee, **changes))      # replace() builds a new record, and __post_init__ checks it

    def _check_manager(self, employee_id, manager_id):
        boss = self.repo.get(manager_id)
        if not boss.active:
            raise InvalidEmployee("the manager has left the company")
        while boss is not None:                      # walk UP the chain: if we meet the employee, it would be a loop
            if boss.id == employee_id:
                raise InvalidEmployee("that would make a management loop")
            boss = self.repo.get(boss.manager_id) if boss.manager_id is not None else None

    def give_raise(self, employee_id, percent):
        if isinstance(percent, bool) or not isinstance(percent, int) or not 0 < percent <= 100:
            raise InvalidEmployee("a raise is a whole percentage above 0 and up to 100")
        employee = self.repo.get(employee_id)
        return self.update(employee_id, salary_cents=(employee.salary_cents * (100 + percent) + 50) // 100)

    def terminate(self, employee_id, on=None):
        employee = self.repo.get(employee_id)
        if not employee.active:
            raise AlreadyTerminated(employee_id)
        reports = self.direct_reports(employee_id)
        if reports:
            raise HasReports(employee_id, [report.name for report in reports])
        return self.repo.save(replace(employee, terminated=on or self.today()))

    # ---- delete ----------------------------------------------------------------------------------
    def delete(self, employee_id):
        """Erase the record completely. Refused while any record (even a former employee's) still names this person as manager."""
        self.repo.get(employee_id)
        reports = self.direct_reports(employee_id, active_only=False)
        if reports:
            raise HasReports(employee_id, [report.name for report in reports])
        self.repo.delete(employee_id)

    # ---- dates -----------------------------------------------------------------------------------
    def tenure(self, employee_id, on=None):
        employee = self.repo.get(employee_id)
        end = on or employee.terminated or self.today()
        return tenure(employee.hired, end)

    def upcoming_anniversaries(self, days=30, on=None):
        """[(employee, date, years)] for active people whose work anniversary falls from `on` to `on + days`, soonest first."""
        start = on or self.today()
        end = start + timedelta(days=days)
        found = []
        for employee in self.repo.all():
            if not employee.active:
                continue
            for year in range(start.year, end.year + 1):
                day = anniversary_in(employee.hired, year)
                if start <= day <= end and year > employee.hired.year:
                    found.append((employee, day, year - employee.hired.year))
        return sorted(found, key=lambda item: (item[1], item[0].name.lower()))

    # ---- reports ---------------------------------------------------------------------------------
    def headcount(self):
        counts = defaultdict(int)
        for employee in self.repo.all():
            if employee.active:
                counts[employee.department] += 1
        return dict(sorted(counts.items()))

    def payroll_cents(self, department=None):
        return sum(e.salary_cents for e in self.repo.all() if e.active and (department is None or e.department == department))

    def org_chart(self, root_id=None):
        """A text tree. With no root it shows everyone who has no manager."""
        people = [e for e in self.repo.all() if e.active]
        children = defaultdict(list)
        for employee in people:
            children[employee.manager_id].append(employee)
        for group in children.values():
            group.sort(key=lambda employee: (employee.name.lower(), employee.id))
        lines = []

        def walk(employee, depth):
            lines.append(f"{'  ' * depth}{employee.name} ({employee.title})")
            for child in children[employee.id]:
                walk(child, depth + 1)

        for top in ([self.repo.get(root_id)] if root_id is not None else children[None]):
            walk(top, 0)
        return "\n".join(lines)
