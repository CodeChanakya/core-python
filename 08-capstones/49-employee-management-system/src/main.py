"""Eight demos of the employee system. 'Today' is fixed at 15 June 2026, so every run prints the same."""
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from hr import EmployeeService, HRError, InMemoryRepository, JsonRepository
from hr.dates import anniversary_in

TODAY = date(2026, 6, 15)


def pay(cents):
    return f"{cents // 100:,}.{cents % 100:02d}"


def main():
    hr = EmployeeService(InMemoryRepository(), today=lambda: TODAY)

    print("1. Hire a small company")
    ceo = hr.hire("Meera Rao", "Meera@Example.com", "Management", "CEO", 25_000_00, hired=date(2015, 3, 1))
    cto = hr.hire("Dev Shah", "dev@example.com", "Engineering", "CTO", 18_000_00, hired=date(2018, 2, 28), manager_id=ceo.id)
    asha = hr.hire("Asha Nair", "asha@example.com", "Engineering", "Engineer", 9_500_00, hired=date(2020, 2, 29), manager_id=cto.id)
    ravi = hr.hire("Ravi Iyer", "ravi@example.com", "Engineering", "Tester", 7_200_00, hired=date(2023, 6, 20), manager_id=cto.id)
    hr.hire("Kiran Das", "kiran@example.com", "Sales", "Account Manager", 6_800_00, hired=date(2026, 1, 12), manager_id=ceo.id)
    print("   ids, in the order they were hired:", [employee.id for employee in hr.repo.all()])
    print("   emails are stored in lower case:", hr.get(ceo.id).email)
    print()

    print("2. Read and search")
    print("   Engineering:", [employee.name for employee in hr.search(department="engineering")])
    print("   names containing 'AN', any case:", [employee.name for employee in hr.search(name_contains="AN")])
    print("   headcount:", hr.headcount())
    print("   payroll of Engineering:", pay(hr.payroll_cents("Engineering")))
    print()

    print("3. Update: records are frozen, so an update makes a new record")
    before = hr.get(ravi.id)
    after = hr.update(ravi.id, title="Senior Tester")
    print("   title before and after:", before.title, "->", after.title, "| different objects:", before is not after)
    raised = hr.give_raise(ravi.id, 10)
    print("   a 10% raise on 7,200.00:", pay(before.salary_cents), "->", pay(raised.salary_cents))
    print()

    print("4. Changes that must be refused")
    for label, action in [("same email, other case", lambda: hr.hire("X", "ASHA@example.com", "Sales", "Rep", 100)),
                          ("hired next year", lambda: hr.hire("Y", "y@example.com", "Sales", "Rep", 100, hired=date(2027, 1, 1))),
                          ("make the CEO report to Asha", lambda: hr.update(ceo.id, manager_id=asha.id)),
                          ("change the id", lambda: hr.update(ravi.id, id=99)),
                          ("let the CTO leave", lambda: hr.terminate(cto.id)),
                          ("delete the CTO", lambda: hr.delete(cto.id))]:
        try:
            action()
        except HRError as error:
            print(f"   {label:<29}-> {type(error).__name__}: {error}")
    print()

    print("5. The org chart")
    print(hr.org_chart())
    print()

    print("6. Dates, with today = 2026-06-15")
    for employee in (ceo, asha, ravi):
        years, months = hr.tenure(employee.id)
        print(f"   {employee.name:<10} hired {employee.hired}: {years} years, {months} months")
    print("   anniversaries in the next 30 days:")
    for employee, day, years in hr.upcoming_anniversaries(30):
        print(f"     {day}  {employee.name} ({years} years)")
    print("   Asha started on 29 Feb 2020. Her anniversaries:", anniversary_in(asha.hired, 2027), "(common year) and", anniversary_in(asha.hired, 2028), "(leap year)")
    print()

    print("7. Leaving the company")
    hr.terminate(ravi.id, on=date(2026, 6, 1))
    print("   Ravi's tenure is counted up to the day he left:", hr.tenure(ravi.id))
    print("   headcount now:", hr.headcount(), "| still searchable with active_only=False:", len(hr.search(active_only=False)))
    try:
        hr.update(ravi.id, title="Boss")
    except HRError as error:
        print("   changing a former employee ->", error)
    print()

    print("8. A JSON file survives a restart, and no temporary file is left behind")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "staff.json"
        first = EmployeeService(JsonRepository(path), today=lambda: TODAY)
        one = first.hire("Meera Rao", "meera@example.com", "Management", "CEO", 25_000_00, hired=date(2015, 3, 1))
        first.give_raise(one.id, 4)
        second = EmployeeService(JsonRepository(path), today=lambda: TODAY)
        print("   after reopening:", second.get(one.id).name, pay(second.get(one.id).salary_cents), second.get(one.id).hired)
        print("   next id continues:", second.hire("Dev Shah", "dev@example.com", "Engineering", "CTO", 100_00).id)
        print("   files in the folder:", sorted(p.name for p in Path(folder).iterdir()))


if __name__ == "__main__":
    main()
