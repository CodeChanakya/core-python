from datetime import date

due, returned = date(2026, 6, 15), date(2026, 6, 15)

late_days_wrong = returned.day - due.day + 1                     # "counting both ends"
late_days = (returned - due).days                                # a real subtraction of dates

print("returned ON the due date")
print("  counting both ends  :", late_days_wrong, "day(s) late ->", late_days_wrong * 25, "cents fine  <- unfair")
print("  subtracting dates   :", late_days, "day(s) late ->", late_days * 25, "cents fine")

due, returned = date(2026, 6, 28), date(2026, 7, 3)
print("returned across a month end (28 June -> 3 July)")
print("  day numbers subtracted:", returned.day - due.day, "days <- negative: it ignores the month")
print("  subtracting dates     :", (returned - due).days, "days")
