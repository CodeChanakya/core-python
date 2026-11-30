# Grading rubric: Library Management System (100 points)

Grade yourself honestly, then ask someone else to grade you with the same table. Put your total at the top of your README.

| Area | Points | How to score it |
|---|---:|---|
| **1. Correctness** | 40 | Run `python3 grade.py` (on your code: `LIBRARY_SRC=starter python3 grade.py`). It gives 40 x (tests passing / all tests), rounded. |
| **2. Design** | 20 | See below. |
| **3. Errors and edge cases** | 15 | A refused request must leave no trace. Every error is one of the library's own, with a clear message. |
| **4. Your own tests** | 15 | At least 10 extra tests of your own, in a new file, that check something the given tests do not. |
| **5. Readability and documentation** | 10 | Names, short functions, a docstring on every public function, and a README that says how to run it. |

## 2. Design (20 points)

| Points | What it looks like |
|---:|---|
| 16 to 20 | Each rule is easy to find. Small helper functions (`fine_for`, `_can_take`). No copied-and-pasted blocks. Data is kept in one place (nothing is stored twice). The clock is used everywhere, `date.today()` nowhere. |
| 11 to 15 | Works, but one or two long methods, or a rule repeated in two places, or a second counter that could drift from the loans. |
| 6 to 10 | One huge method does most of the work, or rules are mixed with printing. |
| 0 to 5 | Hard to follow, or the tests only pass because of a special case written for them. |

## 3. Errors and edge cases (15 points)

| Check | Points |
|---|---:|
| Every check is done **before** anything changes (a refused borrow leaves loans, queue and fines as they were) | 5 |
| Each failure raises the specific error named in the rules, never a bare `Exception` or a `KeyError` | 4 |
| Boundaries are right: due date itself is not late, 14 days and 15 days, exactly 5.00 owed, exactly 3 loans | 4 |
| Bad input (`True` as a number, blank names, a non-text ISBN) is refused with a library error | 2 |

## 4. Your own tests (15 points)

| Points | What it looks like |
|---:|---|
| 12 to 15 | 10 or more tests, each with a clear name, covering boundaries and at least one combined scenario (reserve, return, borrow, renew) |
| 7 to 11 | 10 tests, but mostly repeats of the given ones |
| 1 to 6 | Fewer than 10, or tests that cannot fail |
| 0 | None |

## 5. Readability and documentation (10 points)

| Check | Points |
|---|---:|
| Clear names, no one-letter variables outside tiny loops | 3 |
| A docstring on every public class and function | 3 |
| `ruff check` reports nothing (`python3 -m pip install ruff`) | 2 |
| A README with how to run, what you built and what you would improve | 2 |

## Grade bands

| Total | Meaning |
|---:|---|
| 90 to 100 | Ready to be reviewed by a team |
| 75 to 89 | Solid. Fix the weakest area and it is excellent |
| 60 to 74 | Works, with gaps. Read the reference solution once, then rewrite your weakest part from memory |
| below 60 | Go back to Programs 47 to 49, then try again from the starter |

## Bonus (up to 10 points, never more than 100 in total)

| Idea | Points |
|---|---:|
| Save and load the whole library as JSON, with a test (see Program 49) | 4 |
| A command-line interface with `argparse` (see Program 40) | 3 |
| Type hints on every function and `mypy --strict` passing (see Program 43) | 3 |
