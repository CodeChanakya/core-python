# 41 · Automated Business Logic Tests

**Phase 06 · Quality** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `pytest`, plain `assert`, fixtures and `conftest.py`, `@pytest.mark.parametrize` with ids, `pytest.raises(match=...)`, `tmp_path`, `monkeypatch`, `capsys`, `xfail` and custom marks, `pytest.ini`, and money done properly with `Decimal`.

---

## The problem

A shop has rules: ten or more of one item gets 10% off, a coupon needs a minimum spend and an expiry date, orders of 50.00 or more ship free, and tax depends on the region. Every rule is easy to get slightly wrong, and every change to one rule can quietly break another. Nobody wants to re-check forty cases by hand before each release.

This program is a small pricing and checkout engine in `src/pricing/`, and a **test suite** that checks every rule in about a second. The suite uses `pytest`, which most Python teams use instead of `unittest`: tests are plain functions, checks are plain `assert` statements, shared setup lives in **fixtures**, and one test can run against many inputs with **parametrize**. Phase 6 begins here, so this is the first program that needs something installed.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-41.svg"><img alt="Flow of Program 41, Automated Business Logic Tests, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-41.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A till with a checklist taped beside it: every rule has its own tick box, and you can tick all fifty boxes in a second after you change anything. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | pytest collects test_*.py files and test_* functions, rewrites assert statements so a failure shows both sides, builds fixtures by name from the test signature (conftest.py shares them), runs each parametrize case as its own test, and tears down fixtures in reverse order after yield. Decimal with ROUND_HALF_UP gives exact cents; passing today in keeps the code pure. |

<details>
<summary>Text version of the flow</summary>

1. **A cart and a coupon** (input): Items, quantities, prices as text, a region and today's date. (`src/pricing/cart.py`)
2. **Apply the rules in order** (work): Bulk discount, then coupon, then tax on the goods, then shipping. (`src/pricing/checkout.py`)
3. **Refuse nonsense** (check): Floats, empty carts, expired coupons and unknown regions raise clear errors. (`src/pricing/discounts.py`)
4. **An invoice** (store): One frozen record with every amount, so nothing is worked out twice. (`src/pricing/checkout.py`)
5. **A receipt, and a green test run** (result): Text for the customer, and fixtures plus parametrize checking every rule. (`tests/test_checkout.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | The engine in action: rounding, a cart, a coupon, free shipping and tax by region. |
| 2 | [`src/pricing/money.py`](src/pricing/money.py) | Why money is a `Decimal` rounded half-up, and why a `float` is refused. |
| 3 | [`src/pricing/cart.py`](src/pricing/cart.py) | A cart that merges lines and rejects bad quantities and prices. |
| 4 | [`src/pricing/discounts.py`](src/pricing/discounts.py) | Bulk discount and coupons, with the date passed in. |
| 5 | [`src/pricing/checkout.py`](src/pricing/checkout.py) | The order of the rules, ending in an `Invoice`. |
| 6 | [`tests/conftest.py`](tests/conftest.py) | Fixtures shared by every test file. Read this before the tests. |
| 7 | [`tests/test_checkout.py`](tests/test_checkout.py) | Parametrize, `raises`, `monkeypatch`, `xfail` and a `slow` mark. |
| 8 | [`pytest.ini`](pytest.ini) | Where the tests look for the code, and the marks they may use. |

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
1. Money is a Decimal, rounded half-up
   to_money('2.675')  : 2.68 (a float gives 2.67 here)
   to_money('10')     : 10.00
   to_money(19.99)    : use a string or Decimal for money, not a float

2. A cart merges the same item
   BULB Light bulb   10 x   3.50 =   35.00
   LAMP Desk lamp     1 x  34.99 =   34.99
   PEN  Gel pen       4 x   1.50 =    6.00
   units: 15 | subtotal: $75.99

3. Checkout: bulk discount, no coupon, California
Subtotal                $75.99
Bulk discount           $-3.50
Tax (CA)                 $5.26
Shipping                 $0.00
TOTAL                   $77.75

4. The same cart with the SAVE10 coupon
Subtotal                $75.99
Bulk discount           $-3.50
Coupon SAVE10           $-7.25
Tax (CA)                 $4.73
Shipping                 $0.00
TOTAL                   $69.97

5. Coupons that cannot be used
    coupon OLD expired on 2026-01-31
    coupon BIG needs a spend of $500.00

6. Free shipping starts at exactly 50.00
   goods 49.99 -> shipping 5.99
   goods 50.00 -> shipping 0.00

7. The same 100.00 order in four regions
   CA: tax  7.25  total 107.25
   NY: tax  4.00  total 104.00
   TX: tax  6.25  total 106.25
   OR: tax  0.00  total 100.00

8. Mistakes are refused with a clear message
   empty cart     : cannot check out an empty cart
   quantity 0     : quantity must be a whole number of at least 1
   unknown region : unknown region 'ZZ'
```

## What happens when you run it

1. `to_money` turns text into a `Decimal` with two places and rounds **half-up**, as a shop does. `2.675` becomes `2.68`. A float is refused, because by the time you hold `19.99` as a float it is already slightly wrong.
2. `Cart.add` checks the price and quantity, then merges lines with the same `sku`. Adding the same item at a different price is refused, so one `sku` never has two prices.
3. `checkout` applies the rules in a fixed order: **bulk discount**, then **coupon**, then **tax on the discounted goods**, then **shipping**. Shipping is free when the discounted goods reach 50.00, and it is not taxed.
4. A coupon needs a minimum spend and may expire. The date is a parameter (`today`), so a test on any day gives the same answer. The code never calls `date.today()`.
5. The result is a frozen `Invoice`, and `render` turns it into the receipt text.

## How pytest finds and runs the tests

```text
python3 -m pip install -r requirements-dev.txt     # once, from the repo root
./run.sh --test                                   # same as: python3 -m pytest -v tests
python3 -m pytest tests -k coupon                  # only tests with "coupon" in the name
python3 -m pytest tests -m "not slow"              # leave out the slow mark
python3 -m pytest tests -x                         # stop at the first failure
python3 -m pytest tests --lf                       # re-run only what failed last time
```

pytest looks in the folder for files named `test_*.py`, and in them for functions named `test_*`. A test **passes** unless something raises. So the check is the plain `assert`, and when one fails pytest shows both sides of the comparison.

## Fixtures: setup you share

A **fixture** is a function marked `@pytest.fixture`. A test asks for it by writing its name as a parameter:

```python
def test_subtotal(small_cart):          # pytest calls small_cart() and passes the result in
    assert small_cart.subtotal == Decimal("18.50")
```

- Fixtures in `conftest.py` are shared by every test in that folder, with no import.
- A fixture can use another fixture (`small_cart` asks for `cart`), so setup is built up in small pieces.
- Each test gets a **new** result, so tests cannot affect each other.
- Code after `yield` in a fixture runs when the test is over. That is where you clean up.
- Built-in fixtures: `tmp_path` (a fresh temporary folder), `monkeypatch` (change an environment variable and undo it afterwards), `capsys` (capture what was printed).

## parametrize: one test, many inputs

```python
@pytest.mark.parametrize("quantity, expected", [(1, "0.00"), (9, "0.00"), (10, "3.50")], ids=["one", "just-below", "exactly-ten"])
def test_bulk_discount(quantity, expected): ...
```

This makes three separate tests, each reported on its own. Put the **boundary** values in the table (9 and 10, 49.99 and 50.00), because that is where rule bugs live.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `assert a == b` | The check. If it is false, the test fails and pytest shows `a` and `b`. |
| `pytest.raises(Error, match="text")` | Passes only if the block raises that error, and its message matches the text. |
| `@pytest.fixture` | Marks a function whose result tests ask for by name. |
| `yield` in a fixture | Everything after it runs after the test, even if the test failed. |
| `conftest.py` | A file pytest reads by itself, for fixtures shared by a folder. |
| `@pytest.mark.parametrize` | Runs the test once per row of inputs. |
| `ids=[...]` | Names for the rows, so failures read `test_x[half-up]` and not `test_x[2-3]`. |
| `@pytest.mark.xfail(strict=True)` | "Expected to fail." If it unexpectedly passes, the run fails, so you remember to remove the mark. |
| `@pytest.mark.slow` | A mark of your own, listed in `pytest.ini`, so `-m "not slow"` can leave it out. |
| `tmp_path` | A new empty folder for this test, deleted by pytest later. |
| `monkeypatch.setenv(...)` | Changes an environment variable for one test only. |
| `capsys.readouterr().out` | What the code printed. |
| `pytest.ini` | Settings: where the code is (`pythonpath = src`), and which marks exist. |
| `Decimal` | Exact decimal numbers. `ROUND_HALF_UP` is how a shop rounds. |

## What changes if you change the code

| Change | What the tests say |
|---|---|
| Apply the coupon before the bulk discount | `test_a_percent_coupon_comes_after_the_bulk_discount` fails: the coupon is 7.00 and not 6.65. |
| Change `>= FREE_SHIPPING_FROM` to `>` | The `"50.00"` row of the shipping test fails. |
| Round tax per line instead of once | `test_tax_is_rounded_once_on_the_whole_order_not_per_line` fails. |
| Change `today > coupon.expires` to `>=` | The `last-day` row fails. |
| Tax the shipping too | `test_shipping_is_not_taxed` fails. |
| Make `cart` a module-level variable, not a fixture | Tests start to fail depending on their order. |

Try each one. A test you have never seen fail is a test you cannot trust yet.

## unittest and pytest, side by side

| | `unittest` (Phases 1 to 5) | `pytest` (from Phase 6) |
|---|---|---|
| A test is | a method of a `TestCase` class | a plain function |
| A check is | `self.assertEqual(a, b)` | `assert a == b` |
| Shared setup | `setUp` and `tearDown` | fixtures, by name |
| Many inputs | `subTest` in a loop | `parametrize`, one result each |
| Needs installing | no | yes: `pip install pytest` |

## Common mistakes

| Mistake | What you see |
|---|---|
| A test function not named `test_...` | It is silently never run |
| Forgetting `assert` | The test always passes (see `broken/no_assert.py`) |
| A module-level list used as a shared cart | Tests pass or fail depending on order |
| Comparing money as floats | A failure of `0.30000000000000004 != 0.3` |
| `pytest.raises` without `match` | Passes for the wrong reason, on any error of that type |
| Calling `date.today()` in the code | Tests that pass today and fail on the day a coupon expires |
| Two test files with the same name in different folders without `__init__.py` | An "import file mismatch" error |

## Tests

91 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_money.py` | Half-up rounding in eight cases, floats refused, nonsense refused and formatting. |
| `test_cart.py` | Merging, defaults, bad quantities and prices, removing, sorted lines and a fresh cart per test. |
| `test_discounts.py` | Bulk boundaries, percent and amount coupons, expiry on the exact day, minimum spend and bad coupons. |
| `test_checkout.py` | The order of the rules, tax by region, rounding once, shipping threshold, refusals, `monkeypatch`, an `xfail` and 500 seeded random carts. |
| `test_receipt.py` | Receipt text, `capsys`, saving into a temporary folder and numbering. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 18 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (91 tests) and `./run.sh --solutions` passes (18 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 42, Payment Service with Test Doubles, tests code that talks to the outside world (a clock, a payment service, e-mail) by swapping those parts for fakes, stubs and mocks.
