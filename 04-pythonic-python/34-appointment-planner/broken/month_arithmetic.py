from datetime import date

january_31 = date(2026, 1, 31)
print("Replacing the month works for the 28th:", date(2026, 1, 28).replace(month=2))
print("Replacing the month for the 31st:", january_31.replace(month=2))
