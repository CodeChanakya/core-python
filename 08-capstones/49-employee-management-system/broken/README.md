# Break it on purpose

Each file needs only Python. Run one, read the message, and say what is wrong before you read the explanation.

```
python3 dates_as_text.py
```

The messages below were captured with Python 3.13.18. Other versions word some of them a little differently.

## Dates kept as text

`dates_as_text.py`

```text
sorted as text : ['2020-12-01', '2021-03-15', '2021-3-5'] <- March 5th sorts after March 15th
sorted as dates: [datetime.date(2020, 12, 1), datetime.date(2021, 3, 5), datetime.date(2021, 3, 15)]
parsing '2021-3-5' as ISO fails: ValueError
Keep real dates inside the program, and write them as ISO text (YYYY-MM-DD) only at the edge.
```

Text sorts letter by letter, so `2021-3-5` lands after `2021-3-15`, and a date in a slightly different format does not even parse. Keep `datetime.date` objects inside the program and use ISO text (`YYYY-MM-DD`) only when reading or writing a file.

## A manager loop

`manager_loop.py`

```text
chain from Asha upwards (stopped after 6 steps): ['asha', 'dev', 'meera', 'asha', 'dev', 'meera']
Without a check, any loop through the tree makes 'walk up to the top' run forever.
```

Nothing stopped the CEO from reporting to Asha, so walking up the chain never reaches the top. `EmployeeService._check_manager` walks up from the new manager and refuses if it meets the employee.

## Writing a file in place

`write_in_place.py`

```text
the write failed: power cut
the file now holds: '{"employees": ["Asha", '
The old data is gone and the new data is half written. Write a temporary file, then os.replace() it.
```

Opening a file with `"w"` empties it immediately. A crash in the middle left half a file and no old data. `JsonRepository` writes a temporary file and then swaps it in with `os.replace`, which is a single step.
