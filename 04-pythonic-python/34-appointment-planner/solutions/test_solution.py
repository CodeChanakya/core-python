import unittest
from datetime import date

from solution import age_on, weekly_dates, working_days_between


class SolutionTest(unittest.TestCase):
    def test_age_before_and_after_the_birthday(self):
        born = date(2000, 6, 15)
        self.assertEqual(age_on(born, date(2026, 6, 14)), 25)
        self.assertEqual(age_on(born, date(2026, 6, 15)), 26)
        self.assertEqual(age_on(born, date(2026, 12, 31)), 26)

    def test_age_of_a_leap_day_baby(self):
        self.assertEqual(age_on(date(2000, 2, 29), date(2026, 2, 28)), 25)
        self.assertEqual(age_on(date(2000, 2, 29), date(2026, 3, 1)), 26)

    def test_working_days(self):
        self.assertEqual(working_days_between(date(2026, 3, 2), date(2026, 3, 9)), 5)
        self.assertEqual(working_days_between(date(2026, 3, 6), date(2026, 3, 9)), 1)
        self.assertEqual(working_days_between(date(2026, 3, 7), date(2026, 3, 9)), 0)
        self.assertEqual(working_days_between(date(2026, 3, 9), date(2026, 3, 9)), 0)

    def test_weekly_dates(self):
        self.assertEqual(weekly_dates(date(2026, 3, 2), 3), [date(2026, 3, 2), date(2026, 3, 9), date(2026, 3, 16)])
        self.assertEqual(weekly_dates(date(2026, 3, 2), 0), [])

    def test_weekly_dates_cross_a_month_end(self):
        self.assertEqual(weekly_dates(date(2026, 2, 23), 2)[1], date(2026, 3, 2))


if __name__ == "__main__":
    unittest.main()
