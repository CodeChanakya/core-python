import dataclasses
from datetime import date

import pytest

from hr import Employee, InvalidEmployee

OK = dict(id=None, name="Asha", email="asha@example.com", department="Eng", title="Dev", salary_cents=100, hired=date(2020, 1, 1))


def make(**changes):
    return Employee(**{**OK, **changes})


def test_a_good_employee():
    employee = make()
    assert employee.active and employee.manager_id is None


def test_an_employee_is_frozen():
    with pytest.raises(dataclasses.FrozenInstanceError):
        make().name = "Other"


@pytest.mark.parametrize("field, value", [("name", ""), ("name", "  "), ("name", None), ("department", " "), ("title", ""),
                                          ("email", "nope"), ("email", "a@b"), ("email", "a b@c.com"), ("email", None),
                                          ("salary_cents", 0), ("salary_cents", -5), ("salary_cents", 9.5), ("salary_cents", True),
                                          ("hired", "2020-01-01"), ("hired", None)])
def test_bad_fields(field, value):
    with pytest.raises(InvalidEmployee):
        make(**{field: value})


def test_nobody_leaves_before_they_arrive():
    with pytest.raises(InvalidEmployee, match="before being hired"):
        make(terminated=date(2019, 12, 31))
    assert not make(terminated=date(2020, 1, 1)).active


def test_a_dict_round_trip_keeps_the_dates():
    employee = make(id=7, manager_id=2, terminated=date(2024, 2, 29))
    data = employee.to_dict()
    assert data["hired"] == "2020-01-01" and data["terminated"] == "2024-02-29"
    assert Employee.from_dict(data) == employee
    assert Employee.from_dict(make().to_dict()).terminated is None
