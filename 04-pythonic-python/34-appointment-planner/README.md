# 34 · Appointment Planner

**Phase 04 · Pythonic Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `datetime`, `date`, `timedelta`, `strptime` and `strftime`, comparing dates, fixed time offsets, `calendar.monthrange`, `pathlib.Path` for files and folders, injecting "today" so tests never depend on the real date.

---

## The problem

Dates look easy until a meeting lands on a Sunday, ends after closing time or overlaps another one. Python has the `datetime` module for dates, times and the gaps between them, and `pathlib` for files and folders. Both are far safer than slicing strings like `"2026-03-02 09:30"` by hand.

The Appointment Planner books meetings of a given length on working days between 09:00 and 17:00. It refuses clashes, lists the free slots for a day, finds the next working day and saves the diary to a text file. The planner never asks the computer for the current date: "today" is passed in, so every test and every run gives the same answer.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-34.svg"><img alt="Flow of Program 34, Appointment Planner, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-34.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A receptionist with a paper diary: she checks that the day is a working day, that the meeting fits between opening and closing, and that the slot is not already taken. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | datetime values are naive here (no timezone), so comparisons are plain; overlap is start < other.end and other.start < end, which makes back-to-back meetings legal. Passing today in, instead of calling now(), makes the code deterministic and testable. pathlib wraps file paths as objects so parts and files need no string slicing. |

<details>
<summary>Text version of the flow</summary>

1. **A title, start text and length** (input): The start arrives as text such as 2026-03-02 09:30. (`main.py`)
2. **Parse into a datetime** (work): strptime turns text into a real datetime, or raises ValueError. (`planner.py`)
3. **Check the rules** (check): Working day, inside 09:00 to 17:00, and no overlap with any booking. (`planner.py`)
4. **Store sorted by start** (store): Appointments stay in time order, saved to diary.txt. (`planner.py`)
5. **Agenda and free slots** (result): The day is listed and the gaps are found with timedelta maths. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Books some meetings, then asks the planner questions. |
| 2 | [`src/planner.py`](src/planner.py) | Read the date helpers first, then `Planner`, then the file functions. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_planner.py`](tests/test_planner.py) | Edge cases: touching meetings, month ends, leap years and weekends. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the unit tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
Today (passed in, not read from the clock): 2026-03-02 Monday

1. Parsing and formatting
   datetime.datetime(2026, 3, 2, 9, 30) -> Monday 02/03/2026 09:30
   '2026-02-30 10:00' is not a valid date and time
   'tomorrow' is not a valid date and time
   '2026-03-02' is not a valid date and time

2. Booking
   booked 09:00-09:30 Standup
   booked 10:00-11:00 Design review
   booked 12:30-13:15 Lunch talk
   booked 15:00-16:30 Retro

3. Refused bookings
   overlap           refused: clashes with Design review (10:00-11:00 Design review)
   touching is fine  accepted
   too late          refused: an appointment must fit between 09:00 and 17:00
   too early         refused: an appointment must fit between 09:00 and 17:00
   a Sunday          refused: 2026-03-01 is a Sunday, not a working day
   no length         refused: an appointment needs a positive length

4. The day
   09:00-09:30 Standup
   10:00-11:00 Design review
   11:00-11:30 Quick chat
   12:30-13:15 Lunch talk
   15:00-16:30 Retro
   meeting minutes: 255
   free for 60 min: [('11:30', '12:30'), ('13:15', '15:00')]
   first free 120 min from 09:00: 2026-03-03 09:00:00

5. Calendar arithmetic
   next working day after 2026-02-27 Friday -> 2026-03-02 Monday
   days until 2026-03-20: 18 | since 2026-02-20: -10
   February 2026 has 28 days; February 2028 has 29
   31 Jan 2026 + 1 month  : 2026-02-28
   30 Nov 2026 + 3 months : 2027-02-28
   09:30 at +02:00 in UTC : 07:30

6. Saving to a file with pathlib
   saved 5 lines to data/2026/diary.txt
   loaded back: 5 appointments, same as before: True
   a missing folder loads empty: 0
   path parts: {'name': 'summary.md', 'stem': 'summary', 'suffix': '.md', 'parent': 'reports', 'as_txt': 'summary.txt'}
```

## What happens when you run it

1. `parse_when` calls `datetime.strptime(text, "%Y-%m-%d %H:%M")`. The format codes say where the year, month, day, hour and minute are. Anything else raises `ValueError`, including a day that does not exist.
2. `Planner.book` builds an `Appointment`, then checks the rules in order: positive length, a working day, inside opening hours, then no overlap with an existing booking.
3. Two meetings overlap when **each starts before the other ends**: `a.start < b.end and b.start < a.end`. A meeting that ends at 10:00 and one that starts at 10:00 only touch, so both are allowed.
4. `free_slots` walks through the day's meetings in order, keeping a `cursor` for "free from here". Each gap before a meeting that is long enough is recorded, then the cursor moves past that meeting.
5. `next_working_day` adds one day at a time with `timedelta(days=1)` until the weekday is Monday to Friday.
6. `save` uses `Path.mkdir(parents=True, exist_ok=True)` and `Path.write_text`. `load` returns an empty planner if the file is missing.
7. "Today" is passed in as `date(2026, 3, 2)`. Nothing here calls `date.today()`, so the output is the same every time.

## Dates, times and gaps

```python
date(2026, 3, 2)                      # a day
time(9, 30)                           # a time of day
datetime(2026, 3, 2, 9, 30)           # both together
datetime(2026, 3, 2, 9, 0) + timedelta(minutes=30)   # a datetime plus a gap
date(2026, 3, 20) - date(2026, 3, 2)  # a gap: timedelta(days=18)
```

You can add a `timedelta` to a date and subtract two dates, but you cannot add two dates together.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `datetime.strptime(text, fmt)` | Read text into a datetime ("parse time"). |
| `f"{moment:%H:%M}"` / `strftime` | Write a datetime as text ("format time"). |
| `%Y %m %d %H %M` | Year, month, day, hour (24-hour), minute. |
| `timedelta(days=1, minutes=30)` | A length of time. |
| `date.weekday()` | Monday is 0 and Sunday is 6. |
| `datetime.combine(day, time)` | Join a date and a time of day. |
| `.date()` and `.time()` | Split a datetime back into its two parts. |
| `.replace(day=1)` | Copy with one part changed. |
| `calendar.monthrange(y, m)` | `(weekday of the 1st, days in the month)`. |
| `timezone(timedelta(hours=2))` | A fixed offset from UTC. |
| `Path("a/b.txt").stem` | `"b"`. Also `.name`, `.suffix`, `.parent`. |
| `Path.mkdir(parents=True, exist_ok=True)` | Make the folder and any missing parents, with no error if it exists. |
| `Path.read_text()` / `write_text()` | Read and write a whole text file. |
| `path / "file.txt"` | Join path parts with `/`, the same on every system. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Use `<=` in `overlaps` | Back-to-back meetings are refused. |
| Check `start.time()` only, not the end | A meeting could run past closing time. |
| Call `date.today()` inside the planner | The output changes every day, and tests fail on some dates. |
| Remove the sort after `book` | `free_slots` would miss gaps, because it relies on time order. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `date(2026, 2, 30)` | `ValueError: day is out of range for month` |
| `datetime + 30` | `TypeError: unsupported operand type(s) for +: 'datetime.datetime' and 'int'` |
| `replace(month=...)` on a month end | `ValueError` for a day that does not exist in the new month |
| Comparing a naive and an aware datetime | `TypeError: can't compare offset-naive and offset-aware datetimes` |
| Adding 24 hours to mean "tomorrow" in a time zone with clock changes | Off by an hour twice a year |
| Building paths with `"folder" + "/" + name` | Breaks on other systems; use `Path` |

## Tests

25 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `DateHelpersTest` | Parsing, invalid text, weekday names, working days, weekends, day gaps, leap years, month ends and UTC conversion. |
| `AppointmentTest` | End time, text form and every overlap case including touching meetings. |
| `PlannerTest` | Clashes, working hours, closing time, free slots, first free time, weekends and totals. |
| `FileTest` | Saving and loading in a new folder, a missing file, an empty diary and `pathlib` parts. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (25 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 35, the Log Pattern Finder, closes Phase 4 by finding structure in text with regular expressions.
