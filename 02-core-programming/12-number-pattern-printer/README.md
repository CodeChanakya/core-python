# 12 · Number Pattern Printer

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `for` over `range`, `while`, `break`, `continue`, `for`-`else`, nested loops, building text with `*` and `join`.

---

## The problem

Computers are good at doing the same thing a thousand times without getting bored. Loops are how you ask for that. The Number Pattern Printer uses them to draw triangles and pyramids, print a multiplication table, play FizzBuzz, add up the digits of a number, follow a Collatz chain, and list the primes.

None of these is hard on its own. Together they cover the questions every loop raises: how many times will it run, what changes on each pass, and what makes it stop.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-12.svg"><img alt="Flow of Program 12, Number Pattern Printer, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-12.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A bell-ringer on a clock tower: do one action, check whether it is time to stop, and go round again until the check says so. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | for walks an iterable, while tests a condition. break and continue change the flow of the nearest loop only. The for-else clause runs when the loop finishes without break. Returning data rather than printing keeps the functions testable. |

<details>
<summary>Text version of the flow</summary>

1. **A size or a starting number** (input): Rows for a shape, a limit for FizzBuzz, a start for a Collatz chain. (`main.py`)
2. **for: go through a known range** (work): range(1, rows + 1) gives each row number once, in order. (`patterns.py`)
3. **while: repeat until a condition fails** (check): digit_sum keeps dropping the last digit until nothing is left. (`patterns.py`)
4. **break, continue and else** (store): break leaves the loop, continue skips to the next pass, else runs when nothing broke out. (`patterns.py`)
5. **Lines of text and lists** (result): Functions return data and main.py prints it under headings. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Prints every pattern with a heading. |
| 2 | [`src/patterns.py`](src/patterns.py) | Eight functions. Start with `triangle`, then `digit_sum`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_patterns.py`](tests/test_patterns.py) | Small inputs with answers you can check by hand. |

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
--- Triangle, 4 rows
*
**
***
****

--- Pyramid, 4 rows
   *
  ***
 *****
*******

--- Number staircase, 5 rows
1
12
123
1234
12345

--- Table of 7, first five lines
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35

--- FizzBuzz to 15
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz

--- Digit sums
7 -> 7
1234 -> 10
999 -> 27
0 -> 0

--- Collatz from 6
6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1
8 steps

--- First multiple of 7 above 50
56

--- Odd numbers to 10
[1, 3, 5, 7, 9]

--- Primes to 30
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

## What happens when you run it

1. `triangle(4)` loops `row` over 1, 2, 3, 4. Each pass adds `"*" * row` to a list: one star, two, three, four.
2. `pyramid(4)` also loops over the rows. For each row it builds spaces first, then an odd number of stars (`2 * row - 1`), and joins them with `+`.
3. `digit_sum(1234)` uses `while`: it takes `1234 % 10` (4), adds it, then does `1234 // 10` (123), and repeats until the number is 0.
4. `primes_up_to(30)` has a loop inside a loop. If any divisor divides the candidate, `break` leaves the inner loop. If none does, the `else` attached to the inner `for` runs and the candidate is saved.

## Choosing a loop

| You know... | Use | Example |
|---|---|---|
| How many times, or a collection to go through | `for` | `for row in range(1, 5):` |
| Only the condition to stop | `while` | `while number > 0:` |
| That it ends from the inside | `while True:` plus `break` | `first_multiple_above` |

## Every symbol, one by one

```python
for row in range(1, rows + 1):
```

| Piece | Meaning |
|---|---|
| `for row in ...:` | Run the indented block once for each value, giving `row` that value each time. |
| `range(1, 5)` | 1, 2, 3, 4. The start is included and the end is not. |
| `range(5)` | 0 to 4, starting from 0. |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1. The third number is the step. |

```python
while number > 0:
    total += number % 10
    number //= 10
```

| Piece | Meaning |
|---|---|
| `while test:` | Check the test, run the block if true, then check again. |
| `%` and `//` | Remainder and whole-number division (Program 7). `1234 % 10` is 4 and `1234 // 10` is 123. |
| `+=`, `//=` | Update a variable using its own value. |

| Keyword | What it does |
|---|---|
| `break` | Leaves the nearest loop at once. |
| `continue` | Skips the rest of this pass and goes to the next. |
| `else` on a loop | Runs when the loop ended normally, not through `break`. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `range(1, rows + 1)` to `range(1, rows)` | One row is missing. The shape tests fail. |
| Remove `number //= 10` | The loop never ends: `number` never changes. Press Ctrl+C to stop it. |
| Move `primes.append` out of the `else` | Every number is saved, not only the primes. |
| Replace `continue` with `break` in `odd_numbers` | The loop stops at 2 and returns `[1]`. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `range(1, 5)` when you meant 1 to 5 | Runs, prints 1 to 4 |
| A `while` whose condition never changes | The program hangs. Ctrl+C stops it. |
| Missing colon after `for` | `SyntaxError: expected ':'` |
| No indent under `for` | `IndentationError: expected an indented block after 'for' statement` |
| Changing a list while looping over it | Skipped items, no error |

## Tests

20 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `ShapeTest` | Triangle, empty triangle, pyramid, a shared centre column and the number staircase. |
| `TableAndFizzBuzzTest` | Table lines, the default length, each FizzBuzz word and the length of 100. |
| `WhileLoopTest` | Digit sums including zero and negatives, the Collatz chain, 1, and a refused 0. |
| `BreakAndContinueTest` | First multiple, an exact multiple, odd numbers, primes, below two and exactly two. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 1, 3, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (20 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 13, the Student Marks Analyzer, stores many marks in a list and works out totals, averages and rankings.
