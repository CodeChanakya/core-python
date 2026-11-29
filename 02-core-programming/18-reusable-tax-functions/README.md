# 18 · Reusable Tax Functions

**Phase 02 · Core Programming** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `def`, parameters and arguments, `return`, default values, keyword arguments, `*args`, `**kwargs`, keyword-only parameters, returning several values, docstrings, a small recursive function.

---

## The problem

Tax, GST and take-home pay are calculated the same way for every customer. Copying the same twelve lines for each one is how a bug gets fixed in one place and left alive in three others. A function gives a piece of logic a name, takes its inputs as parameters and hands back an answer, so you write it once and call it as often as you like.

The Reusable Tax Functions program builds a small toolbox: income tax by slab, GST on a price, a bill split into base and tax, take-home pay with optional extras, and a few helpers that show how parameters work. The slab rates are made up for teaching and are **not** current tax law.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-18.svg"><img alt="Flow of Program 18, Reusable Tax Functions, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-18.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A vending machine: put in what it asks for, it does one job the same way every time, and a single item drops out. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | Parameters are local names bound to the arguments. Defaults are evaluated once at definition time. *args collects extras into a tuple, **kwargs into a dict, and a bare * makes later parameters keyword-only. Recursion needs a base case. |

<details>
<summary>Text version of the flow</summary>

1. **Arguments for the parameters** (input): Positional, named, defaulted, or a variable number of them. (`main.py`)
2. **Match arguments to parameters** (check): Python fills required ones first, then defaults, and refuses a missing or surplus one. (`tax.py`)
3. **Run the body** (work): slab_tax walks the slabs from lowest to highest, taxing each slice at its own rate. (`tax.py`)
4. **Defaults made once** (store): A default value is created when def runs, so use None for anything mutable. (`tax.py`)
5. **return hands back one value** (result): A number, a tuple or a string. No return means None. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Calls every function with simple numbers you can check by hand. |
| 2 | [`src/tax.py`](src/tax.py) | Read `slab_tax` first, then `net_pay`, then the three `*args` / `**kwargs` helpers. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_tax.py`](tests/test_tax.py) | Values worked out by hand, plus checks on defaults and keyword-only parameters. |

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
Slab tax
  income   250,000 -> tax       0.00
  income   500,000 -> tax  10,000.00
  income   800,000 -> tax  30,000.00
  income 1,200,000 -> tax  90,000.00

GST
  default rate (18%): 180.0
  rate 5%, by position: 50.0
  rate 12%, by name: 120.0
  price with GST: 1180.0
  a bill of 1180 is 1000.0 plus 180.0 GST

Take-home pay
  gross 900000: 860000.0
  with a 50000 bonus: 905000.0
  with 100000 deductions: 770000.0

Any number of arguments
  total tax of three incomes: 40000.0
   Asha: age=34, city=Pune
   Dev: (no details)

Defaults that are safe
  first bill : ['pen']
  second bill: ['book']
  your own   : ['paper', 'ink']

A function that calls itself
  5! = 120 | 0! = 1
```

## What happens when you run it

1. `slab_tax(800_000)` walks the slabs. The first 300,000 costs 0%. The next 400,000 (up to 700,000) costs 5%, which is 20,000. The last 100,000 costs 10%, which is 10,000. The total is 30,000.
2. `gst_amount(1000)` has no second argument, so `rate` takes its default, 18.
3. `net_pay(900_000, bonus=50_000)` must name `bonus`, because the bare `*` in the parameter list makes everything after it keyword-only.
4. `total_tax(250_000, 500_000, 800_000)` gathers all three numbers into the tuple `incomes`.
5. `add_to_bill("pen")` and `add_to_bill("book")` each get a fresh list because the default is `None` and the list is created inside.

## The anatomy of a function

```python
def gst_amount(price, rate=18):
    """The GST on a price."""
    return round(price * rate / 100, 2)
```

| Piece | Meaning |
|---|---|
| `def` | Define a function. Nothing runs yet. |
| `gst_amount` | Its name. Use lower case with underscores. |
| `(price, rate=18)` | **Parameters**: the names it uses inside. `rate` has a default. |
| `"""..."""` | A docstring: what the function does. `help(gst_amount)` shows it. |
| `return value` | Hand back `value` and leave the function at once. |
| `gst_amount(1000, 5)` | A **call**. `1000` and `5` are the **arguments**. |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `f(a, b)` | Positional: matched to parameters by position. |
| `f(b=2, a=1)` | Keyword: matched by name, in any order. |
| `rate=18` | A default: used when the caller gives no value. |
| `*incomes` | Collects extra positional arguments into a tuple. |
| `**details` | Collects extra `name=value` arguments into a dict. |
| `def f(a, *, b):` | Everything after the bare `*` must be passed by name. |
| `return a, b` | Returns one tuple, which the caller can unpack: `base, gst = split_gst(1180)`. |
| `float("inf")` | A number larger than any other. Used as "no upper limit". |
| `300_000` | An underscore in a number is only for reading. |
| `factorial(n - 1)` | A function calling itself. Each call has its own `n`. |

Local variables belong to one call. `tax` inside `slab_tax` is a different variable from any `tax` outside. Program 20 explores this fully.

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `round(...)` from `gst_amount` | Results such as `47.699999999999996` appear (Program 6). |
| `bill=None` to `bill=[]` | Items pile up across calls. `test_default_list_is_not_shared_between_calls` fails. |
| Remove the `*` from `net_pay` | `net_pay(900_000, 50_000)` now runs, and 50,000 could be read as a bonus or as deductions without a clue which. |
| Remove the `n <= 1` check in `factorial` | It calls itself forever until `RecursionError`. |

## Common mistakes

| Mistake | What you see |
|---|---|
| A missing argument | `TypeError: gst_amount() missing 1 required positional argument: 'rate'` |
| Too many arguments | `TypeError: ... takes 2 positional arguments but 3 were given` |
| A list or dict as a default | No error. Calls affect each other. |
| No `return` | `None` comes back, and later arithmetic fails with a `TypeError` |
| Printing inside a function instead of returning | Fine to look at, impossible to test or reuse |

## Tests

24 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `SlabTaxTest` | Free slab, exact limits, each slab at its own rate (worked by hand in comments), top slab, zero, negative, custom slabs and "more income never means less tax". |
| `GstTest` | Default rate, rate by position and name, price with GST, splitting back, a tuple of two and a zero rate. |
| `ParametersTest` | Net pay, keyword-only arguments, deductions, `*args`, `**kwargs` sorted, no extras, and the default list that is not shared. |
| `FactorialTest` | The first six values and a refused negative. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 5, with 6 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (24 tests) and `./run.sh --solutions` passes (6 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 19, the Sorting Toolkit, passes functions around as values and writes small ones with `lambda`.
