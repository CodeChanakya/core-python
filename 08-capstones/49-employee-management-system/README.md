# 49 · Employee Management System

**Phase 08 · Capstones** &nbsp;|&nbsp; **Level:** Advanced &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: create, read, update and delete (CRUD) over a **repository** with two interchangeable stores (memory and a JSON file), immutable records changed with `dataclasses.replace`, `datetime.date` arithmetic (tenure, anniversaries, the 29th of February), an injected clock, atomic file writes, validation, a manager tree with cycle protection, and one test suite that runs against both stores.

---

## The problem

Every company keeps records about people: who they are, where they work, who they report to, what they earn and when they started. Four things go wrong again and again: **dates** (is someone hired next year? when is their anniversary if they started on 29 February?), **duplicates** (two people with one email), **loops** (A manages B who manages A), and **data loss** (a file half-written when the power goes).

This capstone is an employee system with full CRUD: hire, read, update, terminate and delete. The data sits behind a **repository** with two implementations, one in memory and one in a JSON file, and a single test suite is run against both. Employees are immutable records, so an update makes a new record. The clock is passed in, so every date rule is tested on exact days. The JSON file is written to a temporary file and then swapped into place, so a crash never leaves half a file.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-49.svg"><img alt="Flow of Program 49, Employee Management System, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-49.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A filing cabinet with a strict clerk. Records are typed forms that cannot be altered once filed; a change means a new form replaces the old one. The clerk checks the date on the wall before every entry. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | The repository pattern hides storage behind five methods, so one parametrised fixture runs the whole suite on both stores. Records are frozen dataclasses; dataclasses.replace re-runs __post_init__, so an update cannot skip validation. Dates stay datetime.date inside the program, with an injected clock for determinism; 29 February is mapped to 28 February in common years. Files are replaced atomically with a temporary file in the same directory and os.replace. |

<details>
<summary>Text version of the flow</summary>

1. **A request** (input): Hire, update, terminate or delete, with the fields as plain values. (`src/hr/service.py`)
2. **Rules and dates** (check): Email free, date not in the future, manager active and no loop. (`src/hr/service.py`)
3. **Build a new record** (work): dataclasses.replace makes a changed copy, and validation runs again. (`src/hr/models.py`)
4. **Store it** (store): Memory or a JSON file written to a temporary file and swapped in. (`src/hr/repository.py`)
5. **Answers** (result): Search, tenure, anniversaries, headcount, payroll and the org chart. (`tests/test_queries.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Eight demos: hiring, searching, updating, refused changes, an org chart, dates, termination and a file that survives a restart. |
| 2 | [`src/hr/models.py`](src/hr/models.py) | The frozen `Employee` record and how it is validated. |
| 3 | [`src/hr/repository.py`](src/hr/repository.py) | The in-memory and JSON stores, with the same methods. |
| 4 | [`src/hr/service.py`](src/hr/service.py) | All the business rules: CRUD, tenure, anniversaries, payroll and the org chart. |
| 5 | [`src/hr/dates.py`](src/hr/dates.py) | Date helpers: end of month, leap years, completed years and months. |
| 6 | [`tests/conftest.py`](tests/conftest.py) | One fixture that gives every test both kinds of store. |
| 7 | [`tests/test_dates.py`](tests/test_dates.py) | The tricky days: 29 February, month ends and year wraps. |
| 8 | [`broken/`](broken/) | Dates as text, a manager loop and a file written in place. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

From Phase 6 on, the tests use pytest. Install the tools once from the repo root with `python3 -m pip install -r requirements-dev.txt`.

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the pytest tests
```

Without the script, it is one command:

```bash
python3 src/main.py
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
1. Hire a small company
   ids, in the order they were hired: [1, 2, 3, 4, 5]
   emails are stored in lower case: meera@example.com

2. Read and search
   Engineering: ['Asha Nair', 'Dev Shah', 'Ravi Iyer']
   names containing 'AN', any case: ['Kiran Das']
   headcount: {'Engineering': 3, 'Management': 1, 'Sales': 1}
   payroll of Engineering: 34,700.00

3. Update: records are frozen, so an update makes a new record
   title before and after: Tester -> Senior Tester | different objects: True
   a 10% raise on 7,200.00: 7,200.00 -> 7,920.00

4. Changes that must be refused
   same email, other case       -> DuplicateEmail: asha@example.com is already used
   hired next year              -> InvalidEmployee: hire date 2027-01-01 is in the future
   make the CEO report to Asha  -> InvalidEmployee: that would make a management loop
   change the id                -> InvalidEmployee: cannot change: id
   let the CTO leave            -> HasReports: employee 2 still has reports: Asha Nair, Ravi Iyer
   delete the CTO               -> HasReports: employee 2 still has reports: Asha Nair, Ravi Iyer

5. The org chart
Meera Rao (CEO)
  Dev Shah (CTO)
    Asha Nair (Engineer)
    Ravi Iyer (Senior Tester)
  Kiran Das (Account Manager)

6. Dates, with today = 2026-06-15
   Meera Rao  hired 2015-03-01: 11 years, 3 months
   Asha Nair  hired 2020-02-29: 6 years, 3 months
   Ravi Iyer  hired 2023-06-20: 2 years, 11 months
   anniversaries in the next 30 days:
     2026-06-20  Ravi Iyer (3 years)
   Asha started on 29 Feb 2020. Her anniversaries: 2027-02-28 (common year) and 2028-02-29 (leap year)

7. Leaving the company
   Ravi's tenure is counted up to the day he left: (2, 11)
   headcount now: {'Engineering': 2, 'Management': 1, 'Sales': 1} | still searchable with active_only=False: 5
   changing a former employee -> an employee who has left cannot be changed

8. A JSON file survives a restart, and no temporary file is left behind
   after reopening: Meera Rao 26,000.00 2015-03-01
   next id continues: 2
   files in the folder: ['staff.json']
```

## What happens when you run it

1. `EmployeeService` is given a repository and a function that says what day it is. Here "today" is fixed at 15 June 2026, so the output never changes.
2. `hire` cleans the text, checks the date is not in the future, checks the email is not taken (in any capitalisation) and that the manager exists and is still working. The repository then gives the new record the next id.
3. `search` filters by department and part of a name, and always sorts the same way. `headcount` and `payroll_cents` count only people who are still there.
4. `update` never changes a record. It builds a new one with `dataclasses.replace(employee, **changes)`, and the new record goes through the same validation as a brand-new one. Fields like `id` and `hired` are not in the allowed list at all.
5. Section 4 tries six forbidden things, and each raises a specific `HRError`. The CEO cannot be made to report to Asha because walking **up** from Asha reaches the CEO: a loop.
6. `org_chart` builds a tree from `manager_id` and prints it with two spaces per level.
7. Dates: Ravi's tenure is **2 years, 11 months**, because his month is not complete until the 20th. Asha started on 29 February, so her anniversary is 28 February in common years.
8. `terminate` records a leaving date, and the tenure of a person who left stops at that date. A former employee cannot be edited.
9. The JSON store writes every change to a temporary file in the same folder and then swaps it in with `os.replace`. The folder at the end holds one file only.

## Memory store, file store, same tests

`conftest.py` defines `repo` with `params=["memory", "json"]`. Every test that asks for `hr` or `repo` runs **twice**, once per store, and the report shows both. That is how you prove two implementations behave the same: you do not write the tests twice.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `date(2026, 6, 15)` | A calendar day with no time. Dates compare with `<`, subtract to a `timedelta`, and have `.weekday()`. |
| `date.fromisoformat("2020-02-29")` | Read ISO text into a date. `.isoformat()` goes back. |
| `timedelta(days=30)` | A length of time. `day + timedelta(...)` is another day. |
| `dataclasses.replace(x, a=1)` | A copy of `x` with field `a` changed. On a frozen dataclass this is the only way to "change" it. |
| `today=date.today` | The clock is a **parameter**. Tests pass `lambda: date(2026, 6, 15)`. |
| `tempfile.mkstemp(dir=...)` | A new, unique file in the same folder as the target. |
| `os.replace(a, b)` | Move `a` over `b` in one step. Readers see the old file or the new one. |
| `os.fsync(fileno)` | Ask the operating system to put the data on the disk now. |
| `except BaseException: ... raise` | Clean up, then let the same error continue. |
| `defaultdict(list)` | A dict that creates an empty list for a new key. |
| `monkeypatch.setattr(...)` | pytest swaps something for a test and puts it back afterwards. |

## The date rules, one by one

| Rule | Why |
|---|---|
| Tenure counts **completed** months | A month is complete when the day of the month has been reached. January 31 to February 28 is 0 months. |
| 29 February becomes 28 February in common years | Without a rule, `date(2027, 2, 29)` is an error. |
| Anniversaries need `year > hired.year` | Nobody has an anniversary on the day they start. |
| The window checks every year it touches | A 30-day window from 20 December must find 5 January. |
| A person who left stops accruing tenure | `tenure` uses the leaving date when there is one. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Use `employee.salary_cents = ...` | `FrozenInstanceError`: records cannot be edited in place |
| Skip `_check_manager` | A loop becomes possible and the loop tests fail |
| Remove `os.replace` and write straight to the file | The failed-write test finds the old file damaged |
| Compare emails without `.lower()` | `ASHA@example.com` is accepted as a different person |
| Use `date.today()` inside the service | Every date test changes with the calendar |
| Forget the Feb 29 rule | `ValueError: day is out of range for month` on 2027-02-29 |

## Common mistakes

| Mistake | What you see |
|---|---|
| Storing dates as text | Wrong sorting and parse errors |
| Calling `date.today()` in the middle of logic | Tests that pass today and fail tomorrow |
| Writing the file with `open(path, "w")` | An empty or half file after a crash |
| Reusing deleted ids | Old references point at a new person |
| Hard-deleting people who left | History and old reports disappear. Terminate first, delete only on purpose |
| Testing one store only | The other store has a different bug |

## Tests

177 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_models.py` | Every validation rule of `Employee`, frozen records and the date round trip to a dict. |
| `test_crud.py` | Hire, read, update, raise, terminate and delete, with each refusal and what it leaves behind. Runs on both stores. |
| `test_queries.py` | Search, direct reports, headcount, payroll and the org chart. Runs on both stores. |
| `test_dates.py` | Leap days, month ends, tenure, next anniversary and a window that crosses New Year. |
| `test_repository.py` | One contract for both stores, then the file: restart, readable JSON, no leftovers, a failed write and a damaged file. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 17 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (177 tests) and `./run.sh --solutions` passes (17 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 50, the Concurrent Order Processing System, puts `asyncio`, queues, retries and thread safety together in one pipeline.
