from datetime import date

import pytest

from hr import (AlreadyTerminated, DuplicateEmail, EmployeeNotFound, HasReports, InvalidEmployee)


def test_hire_gives_ids_in_order_and_stores_the_record(hr):
    first = hr.hire("Asha", "asha@example.com", "Eng", "Dev", 100)
    second = hr.hire("Ravi", "ravi@example.com", "Eng", "Dev", 100)
    assert (first.id, second.id) == (1, 2)
    assert hr.get(1) == first and hr.get(2).name == "Ravi"


def test_hire_defaults_to_today_and_cleans_the_text(hr):
    employee = hr.hire("  Asha  ", "  ASHA@Example.COM ", "Eng", "Dev", 100)
    assert employee.hired == date(2026, 6, 15)
    assert (employee.name, employee.email) == ("Asha", "asha@example.com")


def test_hiring_today_is_allowed_and_tomorrow_is_not(hr):
    hr.hire("A", "a@example.com", "Eng", "Dev", 100, hired=date(2026, 6, 15))
    with pytest.raises(InvalidEmployee, match="future"):
        hr.hire("B", "b@example.com", "Eng", "Dev", 100, hired=date(2026, 6, 16))


def test_duplicate_emails_are_refused_whatever_the_case(team):
    with pytest.raises(DuplicateEmail):
        team.hire("Other", "ASHA@example.com", "Sales", "Rep", 100)
    assert len(team.search()) == 5


def test_a_failed_hire_does_not_use_up_an_id(team):
    with pytest.raises(InvalidEmployee):
        team.hire("", "x@example.com", "Sales", "Rep", 100)
    assert team.hire("New", "new@example.com", "Sales", "Rep", 100).id == 6


def test_the_manager_must_exist_and_be_active(team):
    with pytest.raises(EmployeeNotFound):
        team.hire("X", "x@example.com", "Sales", "Rep", 100, manager_id=99)
    team.terminate(5)
    with pytest.raises(InvalidEmployee, match="left"):
        team.hire("X", "x@example.com", "Sales", "Rep", 100, manager_id=5)


def test_unknown_employee(hr):
    for action in (hr.get, hr.terminate, hr.delete, hr.tenure, hr.direct_reports):
        with pytest.raises(EmployeeNotFound, match="42"):
            action(42)


def test_update_makes_a_new_record(team):
    before = team.get(4)
    after = team.update(4, title="Senior Tester", department="QA")
    assert before.title == "Tester" and after.title == "Senior Tester" and after.department == "QA"
    assert team.get(4) == after and after.hired == before.hired


@pytest.mark.parametrize("changes", [{"id": 9}, {"hired": date(2000, 1, 1)}, {"terminated": date(2026, 1, 1)}, {"colour": "red"}])
def test_fields_that_cannot_be_changed(team, changes):
    with pytest.raises(InvalidEmployee, match="cannot change"):
        team.update(4, **changes)


@pytest.mark.parametrize("changes", [{"name": " "}, {"email": "bad"}, {"salary_cents": 0}])
def test_an_update_that_breaks_a_rule_changes_nothing(team, changes):
    before = team.get(4)
    with pytest.raises(InvalidEmployee):
        team.update(4, **changes)
    assert team.get(4) == before


def test_changing_to_your_own_email_is_fine_but_to_another_is_not(team):
    assert team.update(4, email="RAVI@example.com").email == "ravi@example.com"
    with pytest.raises(DuplicateEmail):
        team.update(4, email="asha@example.com")


def test_a_manager_loop_is_refused(team):
    with pytest.raises(InvalidEmployee, match="loop"):
        team.update(1, manager_id=3)             # CEO under an engineer who is under the CTO who is under the CEO
    with pytest.raises(InvalidEmployee, match="loop"):
        team.update(2, manager_id=2)
    assert team.get(1).manager_id is None


def test_moving_to_a_different_manager_and_to_none(team):
    assert team.update(4, manager_id=1).manager_id == 1
    assert team.update(4, manager_id=None).manager_id is None


@pytest.mark.parametrize("percent, expected", [(10, 792_000), (3, 741_600), (1, 727_200), (100, 1_440_000)])
def test_raise(team, percent, expected):
    assert team.give_raise(4, percent).salary_cents == expected


@pytest.mark.parametrize("percent", [0, -5, 101, 0.5, "10", None, True])
def test_bad_raise(team, percent):
    with pytest.raises(InvalidEmployee):
        team.give_raise(4, percent)


def test_terminate(team):
    left = team.terminate(4, on=date(2026, 6, 1))
    assert left.terminated == date(2026, 6, 1) and not left.active
    assert team.terminate(5).terminated == date(2026, 6, 15)
    with pytest.raises(AlreadyTerminated):
        team.terminate(4)


def test_terminate_before_the_hire_date_is_refused(team):
    with pytest.raises(InvalidEmployee, match="before being hired"):
        team.terminate(4, on=date(2020, 1, 1))
    assert team.get(4).active


def test_a_manager_with_active_reports_cannot_leave(team):
    with pytest.raises(HasReports, match="Asha Nair, Ravi Iyer"):
        team.terminate(2)
    team.terminate(3)
    team.terminate(4)
    assert not team.terminate(2).active


def test_nobody_who_has_left_can_be_updated(team):
    team.terminate(4)
    with pytest.raises(InvalidEmployee, match="left"):
        team.update(4, title="Boss")


def test_delete(team):
    team.delete(5)
    with pytest.raises(EmployeeNotFound):
        team.get(5)
    assert team.hire("New", "new@example.com", "Sales", "Rep", 100).id == 6      # ids are never reused


def test_delete_is_refused_while_anyone_names_them_as_manager(team):
    team.terminate(3)
    team.terminate(4)
    with pytest.raises(HasReports):
        team.delete(2)                                       # their reports have left, but their records still point at 2
    team.delete(3)
    team.delete(4)
    team.delete(2)
    assert [employee.id for employee in team.search(active_only=False)] == [5, 1]
