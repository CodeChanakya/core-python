from datetime import date

import pytest

from hr.dates import anniversary_in, completed_months, is_leap, next_anniversary, tenure


@pytest.mark.parametrize("year, leap", [(2024, True), (2023, False), (1900, False), (2000, True), (2100, False), (2028, True)])
def test_is_leap(year, leap):
    assert is_leap(year) is leap


@pytest.mark.parametrize("hired, year, expected", [
    (date(2020, 2, 29), 2027, date(2027, 2, 28)), (date(2020, 2, 29), 2028, date(2028, 2, 29)), (date(2020, 2, 29), 2100, date(2100, 2, 28)),
    (date(2018, 2, 28), 2028, date(2028, 2, 28)), (date(2015, 12, 31), 2026, date(2026, 12, 31)), (date(2015, 3, 1), 2026, date(2026, 3, 1)),
])
def test_anniversary_in(hired, year, expected):
    assert anniversary_in(hired, year) == expected


@pytest.mark.parametrize("start, end, months", [
    (date(2020, 1, 15), date(2020, 1, 15), 0), (date(2020, 1, 15), date(2020, 2, 14), 0), (date(2020, 1, 15), date(2020, 2, 15), 1),
    (date(2020, 1, 31), date(2020, 2, 29), 0), (date(2020, 1, 15), date(2021, 1, 15), 12), (date(2020, 12, 31), date(2021, 1, 1), 0),
    (date(2015, 3, 1), date(2026, 6, 15), 135), (date(2020, 6, 20), date(2026, 6, 15), 71),
])
def test_completed_months(start, end, months):
    assert completed_months(start, end) == months


def test_completed_months_refuses_a_backwards_range():
    with pytest.raises(ValueError):
        completed_months(date(2020, 1, 2), date(2020, 1, 1))


@pytest.mark.parametrize("start, end, expected", [(date(2015, 3, 1), date(2026, 6, 15), (11, 3)), (date(2026, 1, 12), date(2026, 6, 15), (0, 5)),
                                                  (date(2020, 2, 29), date(2026, 6, 15), (6, 3)), (date(2023, 6, 20), date(2026, 6, 15), (2, 11)),
                                                  (date(2020, 2, 29), date(2021, 2, 28), (0, 11))])
def test_tenure(start, end, expected):
    assert tenure(start, end) == expected


@pytest.mark.parametrize("hired, on, expected", [
    (date(2015, 3, 1), date(2026, 6, 15), (date(2027, 3, 1), 12)), (date(2015, 6, 15), date(2026, 6, 15), (date(2026, 6, 15), 11)),
    (date(2015, 6, 14), date(2026, 6, 15), (date(2027, 6, 14), 12)), (date(2020, 2, 29), date(2026, 6, 15), (date(2027, 2, 28), 7)),
    (date(2020, 2, 29), date(2027, 3, 1), (date(2028, 2, 29), 8)), (date(2026, 6, 15), date(2026, 6, 15), (date(2027, 6, 15), 1)),
])
def test_next_anniversary(hired, on, expected):
    assert next_anniversary(hired, on) == expected


def test_tenure_in_the_service_counts_to_the_leaving_day(team):
    assert team.tenure(1) == (11, 3)
    team.terminate(4, on=date(2024, 6, 20))
    assert team.tenure(4) == (1, 0)
    assert team.tenure(1, on=date(2016, 3, 1)) == (1, 0)


def test_upcoming_anniversaries(team):
    found = [(e.name, day, years) for e, day, years in team.upcoming_anniversaries(30)]
    assert found == [("Ravi Iyer", date(2026, 6, 20), 3)]
    wider = [(e.name, day, years) for e, day, years in team.upcoming_anniversaries(90)]
    assert wider == [("Ravi Iyer", date(2026, 6, 20), 3)]


def test_anniversaries_across_the_new_year_and_leap_day(team):
    found = [(e.name, day, years) for e, day, years in team.upcoming_anniversaries(120, on=date(2027, 1, 1))]
    assert found == [("Kiran Das", date(2027, 1, 12), 1), ("Asha Nair", date(2027, 2, 28), 7), ("Dev Shah", date(2027, 2, 28), 9),
                     ("Meera Rao", date(2027, 3, 1), 12)]


def test_nobody_has_an_anniversary_on_the_day_they_started(team):
    team.hire("New", "new@example.com", "Sales", "Rep", 100)                       # hired today
    assert all(e.name != "New" for e, _, _ in team.upcoming_anniversaries(0))


def test_people_who_left_have_no_anniversaries(team):
    team.terminate(4)
    assert team.upcoming_anniversaries(30) == []
