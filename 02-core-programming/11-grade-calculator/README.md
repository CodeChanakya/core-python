# 11 · Grade Calculator

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `if` / `elif` / `else`, comparison and logical operators in decisions, a conditional expression, truthiness, `match` / `case`, guarding input with an early `raise`.

---

## The problem

Every report card is a set of decisions. Is 74 a B or a C? Does a student with 90 marks but 60% attendance still pass? What should the program do when someone types 105 out of 100?

The Grade Calculator turns marks into a letter, a grade point and a pass or fail, with one extra rule about attendance. It is a small program with many edges, which makes it the right place to learn how Python chooses between paths, and how to write the checks so that the edge values (exactly 40, exactly 90) land where you meant.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-11.svg"><img alt="Flow of Program 11, Grade Calculator, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-11.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A marking desk with a pile of papers: look at each mark, find which band it falls in, and stamp the paper with a letter and a pass or fail. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | The elif chain is an ordered decision list. match uses structural patterns (literals, types, sequences, guards), and case _ is the default. Test both sides of every boundary. |

<details>
<summary>Text version of the flow</summary>

1. **A student, marks and attendance** (input): Six students, with numbers that sit on and next to the boundaries. (`main.py`)
2. **Refuse marks that cannot be real** (check): A chained comparison, 0 <= marks <= 100, raises ValueError before any grading. (`grade.py`)
3. **Find the band** (check): if / elif / else from the top: the first true check wins, so the order matters. (`grade.py`)
4. **Look up the grade point** (work): match compares the letter with five patterns and a catch-all. (`grade.py`)
5. **A report card line** (result): Letter, point and verdict, with a note when attendance is the reason for a fail. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | A table of six students, then a tour of `match`. |
| 2 | [`src/grade.py`](src/grade.py) | Four functions. Read `letter_grade` and `has_passed` first. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_grade.py`](tests/test_grade.py) | Every boundary, each side of it. |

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
Name     Marks  Attend.  Result
Asha        92      88%  A (10) - Pass
Bilal       75      80%  B (8) - Pass
Chitra      59      95%  D (4) - Pass
Dev         40      75%  D (4) - Pass
Esha        39      90%  F (0) - Fail
Farid       88      60%  B (8) - Fail (attendance too low)

The edges of each band:
  100 -> A
   90 -> A
   89 -> B
   75 -> B
   74 -> C
   60 -> C
   59 -> D
   40 -> D
   39 -> F
    0 -> F

match, looking at the shape of a value:
  0          -> zero
  -3         -> negative number
  7          -> whole number
  2.5        -> decimal number
  ''         -> nothing
  'hi'       -> text
  [4, 5]     -> a list starting with 4
  []         -> an empty list
  (1, 2)     -> a list starting with 1
```

## What happens when you run it

1. `result_text(92, 88)` calls `letter_grade(92)`. `check_marks` passes, `92 >= 90` is true, and `"A"` is returned. The other branches are never looked at.
2. `grade_point("A")` uses `match`: the value is compared with each `case` from the top.
3. `has_passed` joins two comparisons with `and`: both must be true.
4. `"Pass" if ... else "Fail"` chooses one of two values in a single expression.
5. For Farid (88 marks, 60% attendance) the marks are fine and the attendance is not, so the extra `if` adds the reason to the text.

## The shape of a decision

```python
if condition_one:
    ...            # runs when the first is true
elif condition_two:
    ...            # runs when the first is false and the second is true
else:
    ...            # runs when none is true
```

| Rule | What it means |
|---|---|
| Top to bottom | Python stops at the first true condition. Later ones are not even evaluated. |
| `elif` and `else` are optional | A plain `if` with no `else` is fine. |
| The colon and the indent | Both are needed, as in Program 4. |
| Truthiness | `if items:` is true for a non-empty list, `if name:` for non-empty text. Program 9 listed what counts as false. |

## Every symbol, one by one

```python
if not 0 <= marks <= 100:
```

| Piece | Meaning |
|---|---|
| `0 <= marks <= 100` | A chained comparison: both halves must hold, and `marks` is evaluated once. |
| `not` | Turns true to false. Here: "the marks are *outside* the range". |

```python
verdict = "Pass" if has_passed(marks, attendance) else "Fail"
```

| Piece | Meaning |
|---|---|
| `A if test else B` | The value is `A` when the test is true, otherwise `B`. It is an expression, so it can sit on the right of `=` or inside an f-string. |

```python
match letter:
    case "A":
        return 10
    case _:
        raise ValueError(...)
```

| Piece | Meaning |
|---|---|
| `match x:` | Compare `x` with each pattern below, in order. |
| `case "A":` | A literal pattern: true when `x == "A"`. |
| `case "A" \| "B":` | Either of two. |
| `case int() if x < 0:` | A type pattern with a *guard*: also needs the condition. |
| `case [first, *_]:` | A sequence pattern: a list with at least one item, naming the first. |
| `case _:` | Matches anything. Put it last, as the "none of the above" branch. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `marks >= 75` to `marks > 75` | 75 becomes a C. `test_every_boundary...` fails and names the mark. |
| Move the `>= 40` check to the top | Everyone with 40 or more gets a D, silently. See `broken/order_of_checks.py`. |
| Remove `case _:` from `grade_point` | An unknown letter returns `None` quietly instead of failing. |
| `and` to `or` in `has_passed` | 90 marks with 50% attendance passes. The attendance tests fail. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `=` instead of `==` in a condition | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` |
| Checks in the wrong order | No error, wrong answers |
| `if x == 1 or 2:` | Always true, because `2` is truthy. Write `x in (1, 2)`. |
| Comparing floats with `==` | Surprises, as in Program 6 |
| `match` where a dictionary would do | Fine, but a dict lookup is shorter for plain value-to-value maps |

## Tests

16 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `LetterGradeTest` | Every boundary and the mark just below it, marks out of range, the error message, and decimals. |
| `GradePointTest` | Each letter, an unknown letter, and lower case. |
| `HasPassedTest` | Enough of both, one mark short, one percent short, both short, and refused input. |
| `ResultTextTest` | A pass, a fail on marks, a fail on attendance, and a mark failure that does not blame attendance. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 6, with 3 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (16 tests) and `./run.sh --solutions` passes (3 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 12, the Number Pattern Printer, repeats work with `for` and `while`, and stops it with `break`.
