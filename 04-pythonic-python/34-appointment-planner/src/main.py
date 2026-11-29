"""Books some meetings, then asks the planner questions."""
import tempfile
from datetime import date, datetime

import planner as p


def main():
    today = date(2026, 3, 2)
    print("Today (passed in, not read from the clock):", today, p.day_name(today))
    print()

    print("1. Parsing and formatting")
    moment = p.parse_when("2026-03-02 09:30")
    print("  ", repr(moment), "->", f"{p.day_name(moment)} {moment:%d/%m/%Y %H:%M}")
    for bad in ["2026-02-30 10:00", "tomorrow", "2026-03-02"]:
        try:
            p.parse_when(bad)
        except ValueError:
            print(f"   {bad!r} is not a valid date and time")
    print()

    print("2. Booking")
    plan = p.Planner()
    day = date(2026, 3, 2)
    for title, start, minutes in [("Standup", "2026-03-02 09:00", 30),
                                  ("Design review", "2026-03-02 10:00", 60),
                                  ("Lunch talk", "2026-03-02 12:30", 45),
                                  ("Retro", "2026-03-02 15:00", 90)]:
        print("   booked", plan.book(title, p.parse_when(start), minutes))
    print()

    print("3. Refused bookings")
    attempts = [("overlap", "2026-03-02 10:30", 30), ("touching is fine", "2026-03-02 11:00", 30),
                ("too late", "2026-03-02 16:30", 60), ("too early", "2026-03-02 08:00", 30),
                ("a Sunday", "2026-03-01 10:00", 30), ("no length", "2026-03-03 10:00", 0)]
    for label, start, minutes in attempts:
        try:
            plan.book("Quick chat", p.parse_when(start), minutes)
            print(f"   {label:17} accepted")
        except ValueError as error:
            print(f"   {label:17} refused: {error}")
    print()

    print("4. The day")
    for appointment in plan.agenda(day):
        print("  ", appointment)
    print("   meeting minutes:", plan.total_minutes(day))
    print("   free for 60 min:", [(f"{a:%H:%M}", f"{b:%H:%M}") for a, b in plan.free_slots(day, 60)])
    print("   first free 120 min from 09:00:", plan.first_free(datetime(2026, 3, 2, 9, 0), 120))
    print()

    print("5. Calendar arithmetic")
    friday = date(2026, 2, 27)
    print("   next working day after", friday, p.day_name(friday), "->", p.next_working_day(friday), p.day_name(p.next_working_day(friday)))
    print("   days until 2026-03-20:", p.days_until(today, date(2026, 3, 20)), "| since 2026-02-20:", p.days_until(today, date(2026, 2, 20)))
    print("   February 2026 has", p.last_day_of_month(2026, 2), "days; February 2028 has", p.last_day_of_month(2028, 2))
    print("   31 Jan 2026 + 1 month  :", p.add_months(date(2026, 1, 31), 1))
    print("   30 Nov 2026 + 3 months :", p.add_months(date(2026, 11, 30), 3))
    print("   09:30 at +02:00 in UTC :", f"{p.to_utc(datetime(2026, 3, 2, 9, 30), 2):%H:%M}")
    print()

    print("6. Saving to a file with pathlib")
    with tempfile.TemporaryDirectory() as folder:
        path = p.save(plan, folder + "/data/2026")
        print("   saved", len(path.read_text().splitlines()), "lines to", path.relative_to(folder))
        again = p.load(folder + "/data/2026")
        print("   loaded back:", len(again.appointments), "appointments, same as before:", again.appointments == plan.appointments)
        print("   a missing folder loads empty:", len(p.load(folder + "/nowhere").appointments))
    print("   path parts:", p.describe_path("notes/reports/summary.md"))


if __name__ == "__main__":
    main()
