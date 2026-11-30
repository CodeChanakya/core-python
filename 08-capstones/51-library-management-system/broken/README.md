# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 days_counted_wrongly.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Counting late days by hand

`days_counted_wrongly.py`

```text
returned ON the due date
  counting both ends  : 1 day(s) late -> 25 cents fine  <- unfair
  subtracting dates   : 0 day(s) late -> 0 cents fine
returned across a month end (28 June -> 3 July)
  day numbers subtracted: -25 days <- negative: it ignores the month
  subtracting dates     : 5 days
```

Subtracting day numbers ignores the month (28 June to 3 July gives -25) and "counting both ends" fines a book returned **on** the due date. Subtract two `date` objects and read `.days`.

## A queue that anyone can jump

`queue_jumper.py`

```text
one copy comes back; the queue is ['Meera', 'Asha']
Dev borrows it <- a stranger took the copy held for Meera
The rule is: free copies are held for the queue. Dev needs MORE free copies than people waiting.
```

The check only asked whether a copy was free, so a stranger took the copy held for Meera. Free copies are held for the queue: a member who is not waiting needs more free copies than people waiting.

## Checking an ISBN by looking at it

`check_digit_by_eye.py`

```text
correct             9780131103627  looks fine: True   check digit agrees: True
last digit changed  9780131103628  looks fine: True   check digit agrees: False
two digits swapped  9780131103267  looks fine: True   check digit agrees: False
The check digit exists to catch typing mistakes. A real check catches a changed digit and a swap.
```

A number that ends in a digit proves nothing. The check digit is calculated from the other twelve, and it catches a changed digit and most swapped digits.
