# 07 · Electricity Bill Generator

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: arithmetic, comparison and logical operators, `//`, `%`, `**`, `divmod`, chained comparisons, `min` and `max`, augmented assignment, operator precedence.

---

## The problem

An electricity bill is charged in slabs: the first 100 units cost one price, the next 100 cost a higher price, and so on. A beginner's first idea is a long chain of `if` statements. There is a shorter way that uses only operators, and it teaches nearly every operator Python has.

This program turns units used into a bill with four slabs, a fixed charge and tax. It also prints a small operator tour, so you can see what `//`, `%`, `**`, chained comparisons and `and` / `or` really return, including the results that surprise people.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-07.svg"><img alt="Flow of Program 07, Electricity Bill Generator, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-07.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A taxi meter that charges a different price for each stretch of the journey: every unit is billed at the price of the stretch it falls in. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | The clamp min(max(x, 0), width) replaces branching. Integer arithmetic avoids float error, and the rounding trick (n*2+d)//(2*d) is round-half-up for non-negative n. |

<details>
<summary>Text version of the flow</summary>

1. **Units used this month** (input): One whole number from the meter, or a list of readings. (`main.py`)
2. **Split the units into slabs** (work): For each slab: the units above its start, no more than its width, no fewer than zero. (`bill.py`)
3. **Multiply by each slab price** (work): Whole paise per unit, so the sums stay exact. (`bill.py`)
4. **Add tax and the fixed charge** (check): Five percent tax rounded half up with whole numbers, then the monthly fixed charge. (`bill.py`)
5. **A table of bills** (result): Units, slab, energy, tax, fixed charge and the amount to pay. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | The tour of operators first, then three bills. |
| 2 | [`src/bill.py`](src/bill.py) | The slab calculation. The line with `min` and `max` is the heart of it. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_bill.py`](tests/test_bill.py) | The edges of each slab, where mistakes hide. |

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
Operators, and what Python answers:
  7 + 2, 7 - 2, 7 * 2    -> (9, 5, 14)
  7 / 2                  -> 3.5
  7 // 2                 -> 3
  -7 // 2                -> -4
  7 % 3                  -> 1
  -7 % 3                 -> 2
  divmod(17, 5)          -> (3, 2)
  2 ** 10                -> 1024
  2 + 3 * 4              -> 14
  (2 + 3) * 4            -> 20
  -2 ** 2                -> -4
  5 == 5.0               -> True
  1 < 5 < 10             -> True
  not (3 > 2)            -> False
  0 or 'default'         -> default
  'a' and 'b'            -> b
  3 in [1, 2, 3]         -> True

Bills, slab by slab:
  Units  Slab      Energy       Tax     Fixed      To pay
      0     0        0.00      0.00     50.00       50.00
     80     1      360.00     18.00     50.00      428.00
    100     1      450.00     22.50     50.00      522.50
    250     3    1,525.00     76.25     50.00    1,651.25
    520     4    4,000.00    200.00     50.00    4,250.00

Running total with +=, as a meter reading comes in:
  +30 units -> 30 units so far
  +45 units -> 75 units so far
  +60 units -> 135 units so far
```

## What happens when you run it

1. `operator_tour()` returns pairs of text and value. The value is worked out by Python, so the table is always right.
2. `energy_charge(units)` loops over the four slabs. For each, `units - start` is the units above the slab's start; `max(..., 0)` stops it going below zero; `min(..., width)` stops it going past the slab's end. What remains is the units inside this slab. The last slab has no width, so it takes everything that is left.
3. `tax` multiplies by the percentage, doubles it, adds 100, and floor-divides by 200, which is "half up" using only whole numbers.
4. `total_bill` adds the three parts. `rupees` uses `divmod(paise, 100)` to split rupees from paise.

## Every operator, one by one

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+ - *` | Add, subtract, multiply | `7 * 2` | `14` |
| `/` | Divide, always a float | `7 / 2` | `3.5` |
| `//` | Divide and round **down** | `7 // 2`, `-7 // 2` | `3`, `-4` |
| `%` | The remainder | `7 % 3`, `-7 % 3` | `1`, `2` |
| `**` | Power | `2 ** 10` | `1024` |
| `== != < <= > >=` | Compare | `5 == 5.0` | `True` |
| `1 < x < 10` | Chained comparison | `1 < 5 < 10` | `True` |
| `and or not` | Logic, and they return one of their operands | `0 or "default"` | `'default'` |
| `in`, `not in` | Is it in the collection? | `3 in [1, 2, 3]` | `True` |
| `is` | Is it the very same object? | `x is None` | for `None` only |
| `+= -= *= //=` | Change a name in one step | `total += 5` | `total = total + 5` |

### Precedence: who goes first

From tightest to loosest: `**`, then unary `-`, then `* / // %`, then `+ -`, then comparisons, then `not`, `and`, `or`. Brackets override everything. If you are not sure, add brackets.

## Every symbol, one by one

```python
above = max(units - start, 0)
in_slab = above if width is None else min(above, width)
```

| Piece | Meaning |
|---|---|
| `units - start` | How many units are above this slab's start. Negative if the use has not reached it. |
| `max(..., 0)` | Raise a negative number to zero: "none of the units are in this slab". |
| `min(above, width)` | Lower anything bigger than the slab's width to the width: "the slab is full". |
| `... if width is None else ...` | The last slab has no width, so it takes all that is left. `is None` is the one place `is` is right. |

```python
return (charge * TAX_PERCENT * 2 + 100) // 200
```

| Piece | Meaning |
|---|---|
| `charge * TAX_PERCENT / 100` | The tax, as an exact fraction. |
| `* 2 ... // 200` | Double the top and bottom so that a half becomes a whole. |
| `+ 100` | Adding half of the divisor before dividing rounds half up. |

## What changes if you change the code

| Change | What happens |
|---|---|
| `(100, 450)` to `(120, 450)` | The first slab is wider. Every edge test that mentions 100 fails. |
| `// 200` to `/ 200` | A float comes out. `rupees` then fails, because `divmod` of a float gives floats. |
| `min` replaced by `max` | Every charge is wrong, and the tests say which slab. |
| `units > 0` to `units >= 0` in `slab_of` | Zero units would say slab 1. The edge test `0: 0` catches it. |

## Common mistakes

| Mistake | What you see |
|---|---|
| `/` where `//` was meant | A float such as `2.5` where a count was needed |
| `=` where `==` was meant | `SyntaxError` inside an `if`, silent mistakes elsewhere |
| `is` instead of `==` | Works for small numbers, fails for big ones |
| `-2 ** 2` | `-4`, not `4` |
| Mixing up `and` / `or` precedence | `a or b and c` is `a or (b and c)` |

## Tests

17 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `EnergyChargeTest` | Zero, inside each slab, exactly on the edges, one unit over, the open slab, negative input, and a steady rise in price. |
| `TaxTest` | Five percent, half a paisa up, under half down, and no charge. |
| `TotalBillTest` | The fixed charge alone, and a worked example. |
| `SlabOfTest` | The slab number on both sides of each edge. |
| `RupeesTest` | Paise shown as rupees. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 6, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (17 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 8, the Text Formatting Toolkit, is about strings: slicing, methods, and the f-string format language.
