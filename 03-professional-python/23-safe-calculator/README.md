# 23 · Safe Calculator

**Phase 03 · Professional Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `try` / `except` / `else` / `finally`, catching specific errors, your own exception classes, `raise`, `raise ... from`, the exception hierarchy, why a bare `except:` is dangerous.

---

## The problem

Programs meet trouble all the time: a user types "abc" where a number belongs, a division by zero, a square root of a negative number. Without a plan, the program stops with a wall of red text. With a plan, it says "that is not a number" and carries on.

The Safe Calculator never crashes on bad input. It parses numbers, applies operators, and turns every failure into a clear message through its own small family of exceptions. It also shows the parts of `try` that people skip (`else` and `finally`), and the one habit that makes bugs invisible: a bare `except:`.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-23.svg"><img alt="Flow of Program 23, Safe Calculator, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-23.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A safety net under a trapeze: the performer does the risky move inside the net, and if they fall, the net catches them and the show goes on. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Exceptions form a class hierarchy; except matches by isinstance, top to bottom. raise X from Y chains the cause. else runs when try raised nothing, finally always runs. Custom exception classes let callers catch your errors without catching everything. |

<details>
<summary>Text version of the flow</summary>

1. **A line typed by a person** (input): Good, bad, empty or silly: the calculator must survive all of it. (`main.py`)
2. **try: attempt the risky part** (work): Parse the numbers and apply the operator inside a try block. (`calc.py`)
3. **except: catch the named errors** (check): ParseError and CalcError are caught in order, most specific first. (`calc.py`)
4. **else and finally** (store): else runs only if nothing failed; finally runs every time. (`calc.py`)
5. **A message, never a crash** (result): run_line always returns text, so a loop of inputs never stops half way. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Runs thirteen lines of input through the calculator, good and bad. |
| 2 | [`src/calc.py`](src/calc.py) | Read the three exception classes first, then `apply`, then `run_line`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_calc.py`](tests/test_calc.py) | Each error is checked for its **type** and its message. |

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
12 + 7          -> 12 + 7 = 19
10 / 4          -> 10 / 4 = 2.5
10 // 4         -> 10 // 4 = 2
2 ** 10         -> 2 ** 10 = 1024
7 % 3           -> 7 % 3 = 1
8 / 0           -> cannot calculate: cannot divide by zero
abc + 1         -> cannot read that: 'abc' is not a number
5 ^ 2           -> cannot read that: unknown operator '^'
3 +             -> cannot read that: write it as: number operator number
sqrt 144        -> sqrt 144 = 12
sqrt -4         -> cannot calculate: cannot take the square root of a negative number
2 ** 100000000  -> cannot calculate: the exponent is too large
10.0 ** 400     -> cannot calculate: the result is too large

The order of events:
  1 + 1    try > else > finally         ('ok', 2)
  1 / 0    try > except > finally       ('failed', 'cannot divide by zero')

The family of errors:
   ParseError -> CalcError -> Exception -> BaseException
   MathDomainError -> CalcError -> Exception -> BaseException
   ParseError is a CalcError: True

safe_divide(9, 3): 3.0
safe_divide(9, 0): None | with a default: 0
first_number(['x', '', '4.5', '9']): 4.5

The error: cannot divide by zero
Its cause : ZeroDivisionError - division by zero
```

## What happens when you run it

1. `run_line("8 / 0")` calls `evaluate`, which calls `apply("/", 8, 0)`. Python raises `ZeroDivisionError`. `apply` catches it and raises `MathDomainError("cannot divide by zero")` **from** it, so the original stays attached as `__cause__`.
2. `run_line` has two `except` blocks. `MathDomainError` is not a `ParseError`, so the first does not match. It is a `CalcError`, so the second does.
3. `run_line("12 + 7")` raises nothing, so the `else` block runs and builds the result text.
4. `attempt` logs `try`, then either `else` or `except`, and always `finally`, which is how you see the order.
5. The family printout shows each class followed by its parents, ending before `object`.

## The four blocks

```python
try:
    risky()            # the code that might fail
except SpecificError:  # runs if that error was raised
    handle()
else:
    only_if_no_error() # runs if try finished cleanly
finally:
    always()           # runs no matter what: success, error or return
```

| Block | When it runs |
|---|---|
| `try` | Always first |
| `except X` | If the `try` raised `X` (or a subclass of it) |
| `else` | If the `try` raised nothing |
| `finally` | Always, last. Even if `return` or an unhandled error happens first. |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `except ValueError as error:` | Catch it and call it `error` inside the block. |
| `except (A, B):` | Catch either of two types. |
| `raise ParseError("...")` | Create the error and raise it. |
| `raise X from error` | Raise `X` and record `error` as its cause. |
| `raise` on its own, inside `except` | Raise the error that is being handled again. |
| `class CalcError(Exception):` | Define a new kind of error. |
| `class ParseError(CalcError):` | A more specific kind: catching `CalcError` also catches it. |
| `issubclass(A, B)` | True if `A` is `B` or inherits from it. |
| `pass` | A statement that does nothing, for blocks that must exist. |

Two styles of handling trouble: **look before you leap** (`if b != 0:`) and **ask forgiveness** (`try: ... except ZeroDivisionError`). Python programmers often prefer the second where the failure is rare and checking first would be long or unreliable (a file that might vanish between check and open).

## What changes if you change the code

| Change | What happens |
|---|---|
| Swap the two `except` blocks in `run_line` | Every `ParseError` is reported as "cannot calculate", and the parse test fails. |
| Replace `except ZeroDivisionError` with `except:` in `safe_divide` | A typo in `a / b` such as a text argument is hidden as `default`. |
| Remove `from error` | The error still works, but `__cause__` is `None`, and the clue to the real reason is gone. |
| Put the result text in `try` instead of `else` | An unrelated error while building the text would be caught as if it were a calculation error. |

## Common mistakes

| Mistake | What you see |
|---|---|
| A bare `except:` | Real bugs, even `NameError` typos, are silenced |
| `except Exception` before a specific one | The specific handler never runs, no warning |
| `raise "text"` | `TypeError: exceptions must derive from BaseException` |
| Catching an error and doing nothing (`pass`) | The failure vanishes and the program goes on with bad data |
| Giant `try` blocks | Hard to know which line failed. Keep them small. |

## Tests

30 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `ParseTest` | Whole numbers and decimals, a negative number, text and an empty string refused, and the original error kept as `__cause__`. |
| `ApplyTest` | Each operator, true division, divide-by-zero for three operators, an overflow, a huge exponent refused, a big but fine power, an unknown operator and the error family. |
| `EvaluateTest` | Three parts, `sqrt`, a negative root and wrong shapes. |
| `RunLineTest` | A good line, whole floats, decimals, parse and calculation problems and "it never raises". |
| `FlowTest` | The order of `try`, `else`, `except` and `finally`, an error nobody listed, `safe_divide` and `first_number`. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 3, 4, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (30 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 24, the Bank Account, is the first class: a bundle of data and behaviour that protects its own rules.
