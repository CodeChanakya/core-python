import pytest


def test_search_everyone_sorted_by_name(team):
    assert [employee.name for employee in team.search()] == ["Asha Nair", "Dev Shah", "Kiran Das", "Meera Rao", "Ravi Iyer"]


@pytest.mark.parametrize("department, names", [("Engineering", ["Asha Nair", "Dev Shah", "Ravi Iyer"]), ("engineering", ["Asha Nair", "Dev Shah", "Ravi Iyer"]),
                                               ("Sales", ["Kiran Das"]), ("Legal", [])])
def test_search_by_department(team, department, names):
    assert [employee.name for employee in team.search(department=department)] == names


@pytest.mark.parametrize("text, names", [("an", ["Kiran Das"]), ("NAIR", ["Asha Nair"]), ("zzz", []),
                                         ("", ["Asha Nair", "Dev Shah", "Kiran Das", "Meera Rao", "Ravi Iyer"])])
def test_search_by_name(team, text, names):
    assert [employee.name for employee in team.search(name_contains=text)] == names


def test_search_hides_people_who_left_unless_asked(team):
    team.terminate(5)
    assert "Kiran Das" not in [employee.name for employee in team.search()]
    assert "Kiran Das" in [employee.name for employee in team.search(active_only=False)]


def test_direct_reports(team):
    assert [employee.name for employee in team.direct_reports(2)] == ["Asha Nair", "Ravi Iyer"]
    assert team.direct_reports(3) == []
    team.terminate(4)
    assert [employee.name for employee in team.direct_reports(2)] == ["Asha Nair"]
    assert len(team.direct_reports(2, active_only=False)) == 2


def test_headcount_and_payroll(team):
    assert team.headcount() == {"Engineering": 3, "Management": 1, "Sales": 1}
    assert team.payroll_cents() == 2_500_000 + 1_800_000 + 950_000 + 720_000 + 680_000
    assert team.payroll_cents("Engineering") == 3_470_000
    assert team.payroll_cents("Legal") == 0
    team.terminate(5)
    assert team.headcount() == {"Engineering": 3, "Management": 1}


def test_the_org_chart(team):
    assert team.org_chart().splitlines() == ["Meera Rao (CEO)", "  Dev Shah (CTO)", "    Asha Nair (Engineer)", "    Ravi Iyer (Tester)",
                                             "  Kiran Das (Account Manager)"]


def test_a_branch_of_the_org_chart(team):
    assert team.org_chart(2).splitlines() == ["Dev Shah (CTO)", "  Asha Nair (Engineer)", "  Ravi Iyer (Tester)"]


def test_the_org_chart_leaves_out_people_who_left(team):
    team.terminate(4)
    assert "Ravi" not in team.org_chart()


def test_an_empty_company_has_an_empty_chart(hr):
    assert hr.org_chart() == "" and hr.headcount() == {}
