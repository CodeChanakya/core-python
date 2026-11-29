# 05 · Employee Salary Calculator

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: variables and assignment, names that can be re-pointed, constants by convention, multiple assignment and swapping, whole-number arithmetic, naming rules.

---

## The problem

A payslip is a small chain of calculations. Basic pay leads to allowances, allowances lead to gross pay, deductions lead to net pay. Each result gets a name, and each later line uses those names.

This program computes a monthly salary slip for one employee. It is a calm place to learn what a *variable* is in Python: not a box that holds a value, but a name that points to one, and a name can be pointed somewhere else at any time.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-05.svg"><img alt="Flow of Program 05, Employee Salary Calculator, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-05.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A payslip: start with basic pay, add the extras, take off the deductions, and read the amount that reaches the bank. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Names are bindings to objects. Integers are immutable, so rebinding is the only way a number changes. Whole-rupee arithmetic with // avoids float error without Decimal. |

<details>
<summary>Text version of the flow</summary>

1. **Basic pay and a bonus** (input): Two whole numbers, with names that say what they are. (`main.py`)
2. **Add the allowance** (work): HRA is a fixed share of basic pay. Integer division keeps whole rupees. (`salary.py`)
3. **Apply the tax rule** (check): Only the part of gross pay above the tax-free limit is taxed, and never below zero. (`salary.py`)
4. **Subtract the deductions** (work): Provident fund and tax come off gross pay to give net pay. (`salary.py`)
5. **The slip, and a lesson in names** (result): Aligned amounts with thousands separators, then how a name is re-pointed and swapped. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Builds one slip and prints it, then shows how names behave. |
| 2 | [`src/salary.py`](src/salary.py) | The rates as constants and the five small functions that use them. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_salary.py`](tests/test_salary.py) | Every rule, with the numbers worked out by hand. |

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
Salary slip for Asha Verma
------------------------------------
Basic pay                     50,000
HRA (40% of basic)            20,000
Bonus                          5,000
Gross pay                     75,000
PF (12% of basic)             -6,000
Tax (10% over 50,000)         -2,500
------------------------------------
Net pay                       66,500

A name points at a value, and can be pointed somewhere else:
  salary = 40000
  salary = salary + 5_000  ->  45000
  salary += 1_000          ->  46000

Two names can point at the same value, and swapping needs no helper:
  before: old_basic=40000 new_basic=45000
  after : old_basic=45000 new_basic=40000
```

## What happens when you run it

1. `main()` gives three names a value: `employee`, `basic`, `bonus`.
2. `gross_pay(basic, bonus)` calls `hra(basic)` and adds the three parts. Each function does one small job and has one name.
3. The slip lines use f-strings with a *format spec*: `{amount:,}` puts commas in, and `{text:>12}` right-aligns the text in 12 characters.
4. The second half shows names being re-pointed (`salary = salary + 5_000`), the short form `+=`, and swapping with `a, b = b, a`.

## Every symbol, one by one

```python
HRA_PERCENT = 40
```

| Piece | Meaning |
|---|---|
| `HRA_PERCENT` | A constant by convention: capital letters and underscores. Python will not stop you changing it. |
| `40` | A whole number. The name has no type; the value does. |

```python
return basic * HRA_PERCENT // 100
```

| Piece | Meaning |
|---|---|
| `*` | Multiply. |
| `//` | *Floor division*: divide and drop the fraction. `10_001 * 40 // 100` is `4_000`, not `4_000.4`. |
| `return` | Give this value back to whoever called the function, and leave it. |

```python
old_basic, new_basic = new_basic, old_basic
```

| Piece | Meaning |
|---|---|
| `a, b = x, y` | Assign two names at once. The whole right-hand side is worked out first. |
| Swapping | That is why this swaps cleanly. Other languages need a third variable. |

## Rules for names

| Rule | Example |
|---|---|
| Letters, digits and `_`, and not starting with a digit | `basic_pay`, `bonus2` are fine; `2bonus` is not |
| Case matters | `Basic` and `basic` are different names |
| Not a reserved word | `class`, `for`, `None` are taken (Program 4) |
| Style: `lower_snake_case` for variables and functions | `net_pay`, not `NetPay` or `netPay` |
| Style: `UPPER_SNAKE_CASE` for constants | `TAX_PERCENT` |
| Say what it holds | `employee_count`, not `n` or `x1` |

## What changes if you change the code

| Change | What happens |
|---|---|
| `HRA_PERCENT = 50` | Every slip changes, and `test_hra_is_forty_percent_of_basic` fails and says why. |
| `basic * HRA_PERCENT / 100` (one slash) | The result is a float such as `4000.4`. The slip would show decimals, and the whole-rupee tests would fail. |
| `bonus=0` removed from `gross_pay` | `gross_pay(50_000)` fails with a missing argument. |
| `tax` without `max(..., 0)` | A low salary would get a negative tax, which pays you money. A test catches it. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Using a name before the line that creates it | `NameError: name 'net' is not defined` |
| `=` where `==` was meant, or the other way round | A `SyntaxError`, or a comparison that silently does nothing |
| Expecting `b = a` to copy a list | Both names change together. See `broken/name_is_not_a_copy.py`. |
| Changing a constant in the middle of a program | Every later calculation uses the new value |
| Dividing with `/` and expecting a whole number | A float with a decimal point |

## Tests

14 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `AllowanceTest` | HRA and provident fund, rounding down, and zero. |
| `GrossPayTest` | Basic plus HRA, the bonus, and the default of zero. |
| `TaxTest` | At the limit, below it, only the excess taxed, and one rupee over. |
| `NetPayTest` | Two worked examples, with the arithmetic in comments. |
| `ConstantsTest` | Every setting is a capitalised name. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 6, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (14 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 6, the Money Handling Mini-Lab, shows what goes wrong when money is stored as a float, and the two ways to do it right.
