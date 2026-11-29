# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 impossible_date.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## A date that does not exist

`impossible_date.py`

```text
2026-02-28
Traceback (most recent call last):
  File "impossible_date.py", line 4, in <module>
    print(date(2026, 2, 30))
ValueError: day is out of range for month
```

Python checks every date when it is created, so 30 February raises `ValueError` straight away, instead of quietly rolling into March.

## Adding a number to a datetime

`mixing_types.py`

```text
Plus 30 minutes: 2026-03-02 09:30:00
Traceback (most recent call last):
  File "mixing_types.py", line 5, in <module>
    print("Plus 30:", start + 30)
TypeError: unsupported operand type(s) for +: 'datetime.datetime' and 'int'
```

A `datetime` plus a plain number has no meaning (30 what?). Add a `timedelta` so the unit is clear: `timedelta(minutes=30)`.

## Moving a date by one month with `replace`

`month_arithmetic.py`

```text
Replacing the month works for the 28th: 2026-02-28
Traceback (most recent call last):
  File "month_arithmetic.py", line 5, in <module>
    print("Replacing the month for the 31st:", january_31.replace(month=2))
ValueError: day is out of range for month
```

`replace(month=2)` keeps the day number, so 31 January becomes the impossible 31 February. That is why `add_months` clips the day to the length of the new month.
