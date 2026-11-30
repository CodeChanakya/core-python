# 51 · Library Management System

**Phase 08 · Capstones** &nbsp;|&nbsp; **Level:** Advanced &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: a **solo build**: you get a specification, a starter kit with the shapes of the classes, a test suite that tells you how far you have got, and a grading rubric. Skills used: ISBN-13 check digits, `datetime` rules for loans, fines and renewals, a FIFO reservation queue, an injected clock, custom exceptions, designing a class from a written specification, and testing your own work.

---

## The problem

This is the last program, and it is different: **you build it**. The other 50 programs showed you a finished design and explained it. Here you get the problem, the rules, the tests and a way to grade yourself, and the code is yours to write. A reference solution is in `src/`. Do not open it until you have tried.

A library lends books. A member may hold **3 books** at once, each for **14 days**. A late book costs **25 cents a day**, up to **10.00**. Someone who owes **5.00 or more** may not borrow. When every copy is out, members can **reserve** and wait in line: the first in line gets the next copy. A loan can be **renewed once** for 7 days, unless it is already late or someone is waiting. Book numbers are **ISBN-13s**, whose last digit is a check digit. The full rules are below, and every rule has a test.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-51.svg"><img alt="Flow of Program 51, Library Management System, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-51.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A lending desk with a due-date stamp, a fines jar and a clipboard for people waiting. The librarian follows the written rules, does every check before stamping anything, and a returned book goes to the first name on the clipboard. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | The specification is executable: each rule is a test, the code under test is chosen by an environment variable, and the same suite grades both the reference solution and the learner's starter. Availability is derived from the loan table instead of kept as a second counter, so it cannot drift; every method validates before it mutates; dates come from an injected clock; and the reservation rule (free copies are held for the first N in the queue) is a single helper used by both borrow and reserve. |

<details>
<summary>Text version of the flow</summary>

1. **A request** (input): Borrow, return, renew or reserve, from a member, for an ISBN. (`src/library/service.py`)
2. **All the checks first** (check): Member, book, limits, fines, and whether a copy is free for this person. (`src/library/service.py`)
3. **Change one thing** (work): A loan is created, removed or renewed, or a name joins the queue. (`src/library/models.py`)
4. **Dates from the clock** (store): Due dates and fines come from an injected clock, never from the wall. (`src/library/clock.py`)
5. **Fines and reports** (result): A fine in cents, a place in line, or the overdue list. (`tests/test_renew_and_reports.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | The reference solution in action. Run it to see what "finished" looks like. |
| 2 | [`tests/`](tests/) | The acceptance tests. They define the program. Read them before you write anything. |
| 3 | [`starter/library/`](starter/library/) | Your starting point: errors, data classes and a clock are done. `isbn.py` and `service.py` are yours. |
| 4 | [`RUBRIC.md`](RUBRIC.md) | How the work is graded, out of 100, and what each level looks like. |
| 5 | [`grade.py`](grade.py) | Runs the tests against your code and prints the correctness part of the grade. |
| 6 | [`src/library/`](src/library/) | The reference solution. Look only when you are stuck, or when you have finished and want to compare. |
| 7 | [`broken/`](broken/) | Three classic mistakes in a system like this: counting days wrongly, a queue that jumps, and a check digit done by eye. |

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
1. ISBN-13 and its check digit
   check digit of 978013110362 : 7
   normalised                  : 9780131103627
   refused: '9780131103628' has a wrong check digit
   refused: '97801311036' is not 13 digits
   refused: '978-0-13-11036X-7' is not 13 digits

2. Books and members
   free copies of Learn Python after adding one more: 3
   search 'python': ['Learn Python']

3. Borrowing, and the limits
   borrowed on 2026-06-01 due 2026-06-15
   a fourth book         -> AlreadyBorrowed: Asha already has 'Learn Python'
   the same book twice   -> NoCopyAvailable: no copy of 'SQL for Testers' is free for Ravi
   an unknown book       -> UnknownBook: no book with ISBN 9789999999991

4. Returning: on time, then late
   Asha returns Learn Python on day 10, fine: 0
   she returns SQL for Testers on day 20 (6 days late), fine: 150
   and The C Programming Language on day 50 (36 days late), fine: 900 (the cap)

5. Fines block borrowing until they are paid
   Asha owes: 1050 cents
   refused: BorrowingBlocked
   she pays 6.00, and still owes 450
   now she can borrow: 2026-08-04

6. Reservations: first in line gets the next copy
   Meera reserves SQL for Testers, place: 1
   Asha reserves it too, place: 2
   Asha tries to jump the queue -> NoCopyAvailable
   Meera borrows it, her due date: 2026-08-04 | Asha's place now: 1

7. Renewing
   Ravi renews Learn Python: due 2026-08-04 -> 2026-08-11
   renew a second time       -> a loan can be renewed only once
   renew a book with a queue -> someone is waiting for this book

8. The overdue report
   Meera   SQL for Testers                26 days
   Ravi    Learn Python                   19 days
```

## How to use this program

1. **Run the finished program once.** `python3 src/main.py` shows what you are going to build.
2. **Read the specification** at the top of `starter/library/service.py`, then read the tests in `tests/`, starting with `test_isbn.py`. The tests are the exact meaning of every rule.
3. **Work in `starter/library/`.** `errors.py`, `models.py` and `clock.py` are done. You write `isbn.py` and `service.py`.
4. **Run the tests against your code**, one file at a time:

   ```
   LIBRARY_SRC=starter python3 -m pytest tests/test_isbn.py -q
   ```

   On Windows PowerShell: `$env:LIBRARY_SRC="starter"; python3 -m pytest tests/test_isbn.py -q`. Without `LIBRARY_SRC`, the tests run against the reference solution in `src/`.
5. **Check your progress** with `LIBRARY_SRC=starter python3 grade.py`. It prints how many tests pass and your correctness points out of 40.
6. **Grade the rest** with `RUBRIC.md`, with a friend if you can.
7. **Only then** read `src/library/service.py` and compare. Nobody learns from copying it.

A good order to build in: `check_digit`, `normalize_isbn`, `fine_for`, `add_book` and `add_member`, `borrow`, `return_book`, `pay_fine`, `reserve`, `renew`, then `search` and `overdue_report`.

## What the reference program does

1. `check_digit` multiplies the 12 digits by 1, 3, 1, 3 ... and adds them up. The check digit is what must be added to reach a multiple of 10. `normalize_isbn` strips hyphens and spaces, requires exactly 13 digits and compares the last one.
2. Books are kept by ISBN. Adding the same ISBN again adds copies. Members are numbered from 1.
3. `borrow` makes its checks **in a fixed order** and changes nothing until all of them pass. A loan is due 14 days after today, where "today" comes from the clock.
4. `return_book` subtracts two dates. The fine is 25 cents for each full day late, capped at 10.00. Returning on the due date is free.
5. A member who owes 5.00 or more cannot borrow, until a payment brings the debt under the line.
6. A reservation queue holds the copies that come back. A member in the queue may borrow only if their place is within the number of free copies. A stranger needs **more** free copies than people waiting.
7. `renew` adds 7 days to the **old due date**, once, and not when the book is already late or someone is waiting.
8. `overdue_report` lists the longest overdue first.

## The design decisions worth thinking about

| Decision | Why |
|---|---|
| Availability is **computed** from the loans | A stored counter can drift from the loans. A computed one is always right |
| One helper, `_can_take`, used by `borrow` and `reserve` | The queue rule is written once, so the two cannot disagree |
| The clock is injected | A test can say what day it is, and move it |
| Money is whole cents | As in Program 47 |
| Checks first, changes last | A refused request leaves no trace |
| Errors are specific classes | The caller can react differently to "blocked" and to "no copy" |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `LIBRARY_SRC` | An environment variable. `tests/conftest.py` puts that folder first on `sys.path`, so `import library` finds your code or the reference. |
| `os.environ.get("X", "default")` | Read an environment variable, with a default. |
| `sys.path.insert(0, ...)` | Make Python look in a folder first when importing. |
| `enumerate(text)` | Pairs of (position, character). |
| `(10 - total % 10) % 10` | The amount needed to reach the next multiple of 10, and 0 if already there. |
| `date2 - date1` | A `timedelta`. `.days` is the whole number of days between them. |
| `dict` keyed by a tuple | `self._loans[(member_id, isbn)]`: a loan is found by both parts together. |
| `list.index(x)` | The position of `x` in a list. It raises `ValueError` if absent, so check `in` first. |
| `from .errors import *` | Takes in every name from a module. Fine in a starter file, avoid it in real code. |
| `# noqa: E402` | Tells the linter that an import after other code is on purpose. |

## What changes if you change the reference solution

| Change | What happens |
|---|---|
| `(today - loan.due).days + 1` | A book returned on the due date is fined: the 0-day and 14-day tests fail |
| `_can_take` returns `free > 0` | A stranger takes a held copy: the reservation tests fail |
| `BLOCK_AT_CENTS = 501` | The exact-5.00 test fails |
| Renew from `today` instead of the old due date | The renewal test shows the wrong date |
| Keep a separate `copies_out` counter and forget to update it in `return_book` | `available` drifts, and the two-copy tests fail |
| Check the loan limit after creating the loan | A refused borrow leaves a loan behind |

## Common mistakes

| Mistake | What you see |
|---|---|
| Subtracting day numbers, not dates | Negative days across a month end |
| Changing state, then raising | A refused request that still had an effect |
| Forgetting `queue.remove(member)` after a borrow | The same person holds a place for ever |
| Using `date.today()` in the code | Tests that depend on the real calendar |
| Returning `None` instead of raising | The caller cannot tell success from failure |
| Writing code for the tests instead of the rule | It passes today and breaks on the first new case |

## Tests

102 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_isbn.py` | The check digit, hyphens and spaces, and a dozen kinds of bad ISBN. |
| `test_borrow.py` | Adding books and members, due dates across months and years, the three-book limit, and refusals that change nothing. |
| `test_return_and_fines.py` | Fines from 0 to the cap, the 5.00 block (exactly 4.99, exactly 5.00), payments and bad payments. |
| `test_reservations.py` | Queue places, held copies, two copies and a spare one, and a stranger who must not jump the queue. |
| `test_renew_and_reports.py` | Renewal rules, search, the overdue report and one whole scenario. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 17 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (102 tests) and `./run.sh --solutions` passes (17 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

That is the last program: you have built, tested and documented 51 programs. Take the Mastery checkpoint of Phase 8, then pick something of your own to build.
