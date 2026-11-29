import tempfile
import unittest
from datetime import date, datetime, time

import planner as p

MON = date(2026, 3, 2)


def at(text):
    return p.parse_when(text)


class DateHelpersTest(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(at("2026-03-02 09:30"), datetime(2026, 3, 2, 9, 30))
        self.assertEqual(at("  2026-03-02 09:30 "), datetime(2026, 3, 2, 9, 30))

    def test_parse_rejects_nonsense(self):
        for bad in ["2026-02-30 10:00", "2026-13-01 10:00", "tomorrow", "2026-03-02", "", "2026-03-02 25:00"]:
            with self.assertRaises(ValueError):
                p.parse_when(bad)

    def test_day_names(self):
        self.assertEqual(p.day_name(MON), "Monday")
        self.assertEqual(p.day_name(date(2026, 3, 1)), "Sunday")

    def test_working_days(self):
        self.assertTrue(p.is_working_day(date(2026, 3, 6)))
        self.assertFalse(p.is_working_day(date(2026, 3, 7)))
        self.assertFalse(p.is_working_day(date(2026, 3, 8)))

    def test_next_working_day_skips_the_weekend(self):
        self.assertEqual(p.next_working_day(date(2026, 2, 27)), MON)
        self.assertEqual(p.next_working_day(date(2026, 3, 1)), MON)
        self.assertEqual(p.next_working_day(MON), date(2026, 3, 3))

    def test_days_until(self):
        self.assertEqual(p.days_until(MON, date(2026, 3, 20)), 18)
        self.assertEqual(p.days_until(MON, MON), 0)
        self.assertEqual(p.days_until(MON, date(2026, 2, 20)), -10)

    def test_month_lengths_and_leap_years(self):
        self.assertEqual(p.last_day_of_month(2026, 2), 28)
        self.assertEqual(p.last_day_of_month(2028, 2), 29)
        self.assertEqual(p.last_day_of_month(2026, 12), 31)
        self.assertTrue(p.is_leap(2028))
        self.assertFalse(p.is_leap(2100))
        self.assertTrue(p.is_leap(2000))

    def test_add_months(self):
        self.assertEqual(p.add_months(date(2026, 1, 31), 1), date(2026, 2, 28))
        self.assertEqual(p.add_months(date(2028, 1, 31), 1), date(2028, 2, 29))
        self.assertEqual(p.add_months(date(2026, 11, 30), 3), date(2027, 2, 28))
        self.assertEqual(p.add_months(date(2026, 3, 15), -3), date(2025, 12, 15))
        self.assertEqual(p.add_months(date(2026, 3, 15), 0), date(2026, 3, 15))

    def test_utc_conversion(self):
        self.assertEqual(p.to_utc(datetime(2026, 3, 2, 9, 30), 2).hour, 7)
        self.assertEqual(p.to_utc(datetime(2026, 3, 2, 1, 0), 2).day, 1)
        self.assertEqual(p.to_utc(datetime(2026, 3, 2, 23, 0), -5).day, 3)


class AppointmentTest(unittest.TestCase):
    def test_end_and_text(self):
        a = p.Appointment("Chat", at("2026-03-02 09:45"), 30)
        self.assertEqual(a.end, datetime(2026, 3, 2, 10, 15))
        self.assertEqual(str(a), "09:45-10:15 Chat")

    def test_overlap_rules(self):
        a = p.Appointment("A", at("2026-03-02 10:00"), 60)
        self.assertTrue(a.overlaps(p.Appointment("B", at("2026-03-02 10:30"), 60)))
        self.assertTrue(a.overlaps(p.Appointment("B", at("2026-03-02 09:30"), 60)))
        self.assertTrue(a.overlaps(p.Appointment("B", at("2026-03-02 10:15"), 15)))
        self.assertFalse(a.overlaps(p.Appointment("B", at("2026-03-02 11:00"), 30)))
        self.assertFalse(a.overlaps(p.Appointment("B", at("2026-03-02 09:00"), 60)))


class PlannerTest(unittest.TestCase):
    def setUp(self):
        self.plan = p.Planner()
        self.plan.book("Standup", at("2026-03-02 09:00"), 30)
        self.plan.book("Review", at("2026-03-02 10:00"), 60)

    def test_overlap_refused(self):
        with self.assertRaisesRegex(ValueError, "clashes"):
            self.plan.book("X", at("2026-03-02 10:30"), 15)
        self.assertEqual(len(self.plan.appointments), 2)

    def test_touching_is_allowed(self):
        self.plan.book("Next", at("2026-03-02 11:00"), 30)
        self.plan.book("Before", at("2026-03-02 09:30"), 30)
        self.assertEqual([a.title for a in self.plan.agenda(MON)], ["Standup", "Before", "Review", "Next"])

    def test_hours_and_days(self):
        for start, minutes in [("2026-03-02 08:59", 10), ("2026-03-02 16:30", 60), ("2026-03-02 16:00", 120)]:
            with self.assertRaisesRegex(ValueError, "09:00 and 17:00"):
                self.plan.book("X", at(start), minutes)
        with self.assertRaisesRegex(ValueError, "Sunday"):
            self.plan.book("X", at("2026-03-01 10:00"), 30)

    def test_exactly_closing_time_is_fine(self):
        self.plan.book("Last", at("2026-03-02 16:00"), 60)

    def test_length_must_be_positive(self):
        for minutes in (0, -5):
            with self.assertRaises(ValueError):
                self.plan.book("X", at("2026-03-03 10:00"), minutes)

    def test_free_slots(self):
        slots = self.plan.free_slots(MON, 60)
        self.assertEqual(slots, [(time(11, 0), time(17, 0))])
        self.assertEqual(self.plan.free_slots(MON, 30)[0], (time(9, 30), time(10, 0)))

    def test_free_slots_on_an_empty_day(self):
        self.assertEqual(self.plan.free_slots(date(2026, 3, 3), 480), [(time(9, 0), time(17, 0))])
        self.assertEqual(self.plan.free_slots(date(2026, 3, 3), 481), [])

    def test_first_free(self):
        self.assertEqual(self.plan.first_free(at("2026-03-02 09:00"), 30), at("2026-03-02 09:30"))
        self.assertEqual(self.plan.first_free(at("2026-03-02 09:00"), 120), at("2026-03-02 11:00"))
        self.assertEqual(self.plan.first_free(at("2026-03-02 16:30"), 60), at("2026-03-03 09:00"))

    def test_first_free_skips_weekends(self):
        self.assertEqual(self.plan.first_free(at("2026-03-06 16:45"), 30), at("2026-03-09 09:00"))

    def test_total_minutes(self):
        self.assertEqual(self.plan.total_minutes(MON), 90)
        self.assertEqual(self.plan.total_minutes(date(2026, 3, 3)), 0)


class FileTest(unittest.TestCase):
    def test_round_trip_in_a_new_folder(self):
        plan = p.Planner()
        plan.book("A | with a bar", at("2026-03-02 09:00"), 30)
        plan.book("B", at("2026-03-03 14:00"), 45)
        with tempfile.TemporaryDirectory() as folder:
            path = p.save(plan, folder + "/a/b")
            self.assertTrue(path.exists())
            self.assertEqual(p.load(folder + "/a/b").appointments, plan.appointments)

    def test_missing_file_gives_an_empty_planner(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(p.load(folder).appointments, [])

    def test_empty_planner_saves_an_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(p.save(p.Planner(), folder).read_text(), "")

    def test_path_parts(self):
        info = p.describe_path("notes/reports/summary.md")
        self.assertEqual(info, {"name": "summary.md", "stem": "summary", "suffix": ".md",
                               "parent": "reports", "as_txt": "summary.txt"})


if __name__ == "__main__":
    unittest.main()
