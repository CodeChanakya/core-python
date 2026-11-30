from datetime import date

import pytest

from solution import business_days_between, next_anniversary, years_between


@pytest.mark.parametrize("start, end, years", [(date(2020, 2, 29), date(2021, 2, 28), 0), (date(2020, 2, 29), date(2021, 3, 1), 1),
                                               (date(2015, 3, 1), date(2026, 6, 15), 11), (date(2020, 1, 1), date(2020, 12, 31), 0),
                                               (date(2020, 1, 1), date(2020, 1, 1), 0), (date(2000, 5, 5), date(2026, 5, 5), 26)])
def test_years_between(start, end, years):
    assert years_between(start, end) == years


def test_backwards_ranges_are_refused():
    with pytest.raises(ValueError):
        years_between(date(2021, 1, 1), date(2020, 1, 1))
    with pytest.raises(ValueError):
        business_days_between(date(2021, 1, 1), date(2020, 1, 1))


@pytest.mark.parametrize("hired, on, expected", [(date(2015, 3, 1), date(2026, 6, 15), date(2027, 3, 1)), (date(2015, 6, 15), date(2026, 6, 15), date(2026, 6, 15)),
                                                 (date(2020, 2, 29), date(2026, 6, 15), date(2027, 2, 28)), (date(2020, 2, 29), date(2027, 3, 1), date(2028, 2, 29)),
                                                 (date(2026, 6, 15), date(2026, 6, 15), date(2027, 6, 15))])
def test_next_anniversary(hired, on, expected):
    assert next_anniversary(hired, on) == expected


@pytest.mark.parametrize("start, end, days", [(date(2026, 6, 15), date(2026, 6, 15), 0), (date(2026, 6, 15), date(2026, 6, 20), 5),
                                              (date(2026, 6, 15), date(2026, 6, 22), 5), (date(2026, 6, 20), date(2026, 6, 22), 0),
                                              (date(2026, 6, 1), date(2026, 7, 1), 22)])
def test_business_days_between(start, end, days):
    assert business_days_between(start, end) == days
