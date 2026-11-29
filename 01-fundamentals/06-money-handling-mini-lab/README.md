# 06 · Money Handling Mini-Lab

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: the built-in data types, `type()` and `isinstance()`, why `0.1 + 0.2` is not `0.3`, `Decimal`, storing money as whole paise, rounding rules, splitting a bill fairly.

---

## The problem

Money is the first place a beginner meets a numeric bug that is not their fault. `0.1 + 0.2` is not `0.3` in Python, nor in Java, JavaScript or C. A shop that adds up float prices will, sooner or later, be a paisa out.

This lab tours the data types Python gives you, shows the float problem with real numbers, and then fixes it in the two ways professionals do: `Decimal` for exact decimal arithmetic, and whole paise (a plain `int`) for storage. It ends with a bill split three ways that never loses a paisa.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-06.svg"><img alt="Flow of Program 06, Money Handling Mini-Lab, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-06.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A shopkeeper with a till: money is counted in whole paise, never in fractions, and when a bill is shared, every paisa is handed to someone. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Float is IEEE 754 binary64, so 0.1 has no exact representation. Build Decimal from str, quantize with an explicit rounding mode, and store integer minor units. |

<details>
<summary>Text version of the flow</summary>

1. **A price as text** (input): "19.99" arrives as text, because text has no binary error. (`money.py`)
2. **Decimal reads it exactly** (work): Decimal turns the text into an exact number, then multiplies by 100. (`money.py`)
3. **Round half up to a whole paisa** (check): quantize with ROUND_HALF_UP: 19.995 becomes 2000, 19.994 becomes 1999. (`money.py`)
4. **Keep whole paise as an int** (store): An int cannot drift. Format with divmod only when showing it. (`money.py`)
5. **A split that adds up** (result): divmod gives each person a share and the left-over paise go to the first people. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | The tour: a type table, the float problem, then the two fixes. |
| 2 | [`src/money.py`](src/money.py) | Six small functions. `split_bill` is the one to study. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_money.py`](tests/test_money.py) | Rounding rules and the split, pinned to exact numbers. |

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
The built-in types:
  42         has type int
  3.14       has type float
  'text'     has type str
  True       has type bool
  None       has type NoneType
  (2+3j)     has type complex
  [1, 2]     has type list
  (1, 2)     has type tuple
  {1, 2}     has type set
  {'a': 1}   has type dict

Two small facts about types:
  True + True = 2   (a bool is a kind of int)
  7 / 2 = 3.5, 7 // 2 = 3   (/ always gives a float)

The float problem:
  0.1 + 0.2        = 0.30000000000000004
  0.1 + 0.2 == 0.3 : False
  1.1 * 3          = 3.3000000000000003
  adding 0.10 a hundred times gives 9.99999999999998

Fix 1, Decimal (exact decimal arithmetic, built from text):
  Decimal('0.1') + Decimal('0.2') = 0.3
  Decimal(0.1) built from a float = 0.1000000000000000055511151231257827021181583404541015625

Fix 2, whole paise (an int) for storage:
  '19.99' -> 1999 paise
  3 items  -> 59.97 rupees
  '19.995' rounds half up to 2000 paise
  add 18% GST to 19.99: 23.59

Splitting a bill of 1,000.00 between 3 people:
  shares: 333.34, 333.33, 333.33
  they add up to 1,000.00
```

## What happens when you run it

1. The type table asks Python for `type(value).__name__` of ten values. Everything in Python is an object with a type, even `None` and `True`.
2. The float section prints sums that look wrong. They are not a Python bug. They are how binary floating point works, and every language that uses the same hardware format shows the same numbers.
3. `Decimal("0.1") + Decimal("0.2")` is exactly `0.3`, because `Decimal` works in base ten, the way you do.
4. `to_paise("19.99")` multiplies an exact decimal by 100 and rounds half up. The result is a plain `int`, `1999`, which can be stored, added and compared with no error.
5. `split_bill` uses `divmod` to get both the share and the remainder, and gives the remainder out one paisa at a time.

### The types you will use most

| Type | Example | What it is for |
|---|---|---|
| `int` | `42`, `1_000_000` | Whole numbers, with no size limit |
| `float` | `3.14`, `1e-3` | Approximate decimals: measurements, not money |
| `str` | `"text"` | Text |
| `bool` | `True`, `False` | Yes or no. A kind of `int`: `True + True` is `2` |
| `NoneType` | `None` | "There is no value" |
| `complex` | `2 + 3j` | Engineering and maths |
| `list`, `tuple`, `set`, `dict` | `[1, 2]`, `(1, 2)`, `{1, 2}`, `{"a": 1}` | Collections: Phase 2 |

## Every symbol, one by one

```python
rupees = Decimal(str(text).strip())
return int((rupees * PAISE_PER_RUPEE).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
```

| Piece | Meaning |
|---|---|
| `str(text).strip()` | Make sure it is text, and remove spaces at the ends. |
| `Decimal(...)` | An exact decimal number, built from text. |
| `rupees * PAISE_PER_RUPEE` | Exact multiplication: `19.99 * 100` is exactly `1999.00`. |
| `.quantize(Decimal("1"), rounding=...)` | Round to a whole number, using the rounding rule given. |
| `ROUND_HALF_UP` | Halves go up, the way a shop does it. Python's own `round()` rounds halves to the nearest *even* number, which surprises people. |
| `int(...)` | Turn the exact whole number into a plain `int`. |

```python
each, left_over = divmod(total_paise, people)
return [each + 1 if index < left_over else each for index in range(people)]
```

| Piece | Meaning |
|---|---|
| `divmod(a, b)` | Both `a // b` and `a % b` at once. |
| `each + 1 if index < left_over else each` | A one-line choice: the first `left_over` people pay one more paisa. |
| `[... for index in range(people)]` | Build a list with one value per person. Program 17 explains this fully. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `Decimal(0.1)` in place of `Decimal("0.1")` | A long ugly number: the float's real value. |
| `to_paise("19.995")` using `round(19.995 * 100)` | `1999` or `2000` depending on binary luck. The test pins `2000`. |
| `split_bill` using `total // people` for everyone | The shares no longer add up. `test_shares_always_add_up_to_the_total` fails. |
| `format_paise` without `:02d` | `0.5` for five paise. Two decimals are needed. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `0.1 + 0.2 == 0.3` | `False` |
| `Decimal(0.1)` | `Decimal('0.1000000000000000055511151231257827...')` |
| `int(1.15 * 100)` | `114` |
| `"5" + 5` | `TypeError`: Python will not guess between joining and adding |
| `7 / 2` expecting `3` | `3.5`. Use `//` for a whole-number answer. |

## Tests

23 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `TypeNameTest` | Ten common types, and the fact that a bool is also an int. |
| `ToPaiseTest` | Whole rupees, paise, the float trap (1.15), rounding half up, rounding down, spaces and bad text. |
| `FormatTest` | Always two decimals, thousands separators, zero and negative amounts. |
| `AddPercentTest` | GST, zero percent and half a paisa. |
| `SplitBillTest` | Even and uneven splits, always summing to the total, at most one paisa apart, one person and nobody. |
| `FloatProblemTest` | The float problem itself, as a fact. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (23 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 7, the Electricity Bill Generator, uses the operators to turn units used into a bill with slabs, with no decisions needed.
