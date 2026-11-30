# 48 · E-commerce Order Management

**Phase 08 · Capstones** &nbsp;|&nbsp; **Level:** Advanced &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: frozen and mutable `dataclass`es with validation in `__post_init__`, `Enum` states and a transition table, the **strategy pattern** for discounts and shipping, the observer pattern for events, snapshotting prices into an order, all-or-nothing stock reservation, integer-cent percentage maths, and a test suite that walks every legal and illegal step of an order life cycle.

---

## The problem

An online shop sells things it has in stock, at prices that change, with discounts that stack and a delivery charge that depends on the basket. An order then walks through a life cycle: it is **new**, then **paid**, then **shipped**, then **delivered**, and until it ships it can be **cancelled**. Every step has rules, and every rule is a place for a bug: selling the same last item twice, charging today's price for yesterday's order, shipping something unpaid.

This capstone builds that shop in plain Python. Products, lines and customers are **dataclasses**. The order's status is an **Enum** with a table of allowed moves. Discounts and shipping are **strategies**: small objects with the same method, which the pricing engine can combine in any mix. Stock is reserved **all or nothing**. Listeners (the **observer** pattern) hear about every change. The tests cover all the rules, and a table-driven test tries every pair of statuses.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-48.svg"><img alt="Flow of Program 48, E-commerce Order Management, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-48.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A shop counter with a clipboard. A customer asks for items; the clerk checks the shelves for all of them at once, writes the prices on the slip, works out the total, and then the slip moves along a line: paid, packed, delivered. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | The status is a finite state machine: an Enum plus a dict from state to the frozenset of allowed targets, so legality is data and one parametrised test can try every pair. Pricing uses the strategy pattern (duck-typed objects with one method) so rules compose without if-chains; percentages use integer arithmetic with half-up rounding, and the discount total is capped at the subtotal. Reservation validates everything before mutating anything, which gives all-or-nothing behaviour without needing a rollback. |

<details>
<summary>Text version of the flow</summary>

1. **Customer and items** (input): Who is buying, and a list of (sku, quantity). (`src/shop/orders.py`)
2. **Reserve all or nothing** (check): Every item must be in stock, or none is taken. (`src/shop/catalog.py`)
3. **Price with strategies** (work): Discounts and shipping rules are combined into a quote. (`src/shop/pricing.py`)
4. **The order and its status** (store): Prices are copied in. A table says which moves are allowed. (`src/shop/models.py`)
5. **Events and revenue** (result): Listeners hear every change, and revenue counts only money kept. (`tests/test_events.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Eight demos: a quote with three discounts, free shipping, an oversell attempt, a whole life cycle, refused moves, a cancellation and the event log. |
| 2 | [`src/shop/models.py`](src/shop/models.py) | The dataclasses, the `Status` Enum and the table of allowed moves. |
| 3 | [`src/shop/pricing.py`](src/shop/pricing.py) | Discount and shipping strategies, and the engine that combines them. |
| 4 | [`src/shop/catalog.py`](src/shop/catalog.py) | Stock, and reserving several items all or nothing. |
| 5 | [`src/shop/orders.py`](src/shop/orders.py) | The `OrderService`: place, pay, ship, deliver, cancel, and the listeners. |
| 6 | [`tests/test_lifecycle.py`](tests/test_lifecycle.py) | Every pair of statuses, tried. |
| 7 | [`tests/test_pricing.py`](tests/test_pricing.py) | Each strategy alone, then combined, with the rounding rules. |
| 8 | [`broken/`](broken/) | Selling the last item twice, a price that changes under a paid order, and a status set to anything. |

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
1. A quote with three discounts (each looks at the original prices)
   ORD-0001 for Asha (gold)
      10 x Cable        5.99 =    59.90
       1 x Keyboard    49.99 =    49.99
     subtotal                       109.89
     - bulk 10% on 10+              5.99
     - loyalty                     10.99
     - coupon WELCOME5              5.00
     shipping                         0.00
     TOTAL                           87.91
   rounding is half up, in whole cents: 10% of 10.99 = 1.10

2. A small basket pays for delivery; a big one does not
   ORD-0002 for Ravi (standard)
       2 x Cable        5.99 =    11.98
     subtotal                        11.98
     shipping                         4.99
     TOTAL                           16.97

3. Placing an order reserved the stock
   cables left: 88 (100 - 10 - 2) | keyboards left: 9

4. Selling more than there is: nothing at all is reserved
   refused: MN-4: 3 in stock, 4 wanted
   mice left: 25 | monitors left: 3

5. The whole life cycle
    new -> paid -> shipped -> delivered

6. Moves that are not allowed
   pay the wrong amount      -> PaymentMismatch: order ORD-0002 costs 1697 cents, 1 paid
   ship before paying        -> InvalidTransition: order ORD-0002 cannot go from new to shipped
   cancel a delivered order  -> InvalidTransition: order ORD-0001 cannot go from delivered to cancelled

7. Cancelling a paid order refunds it and puts the stock back
   refund: 16.97 | cables left: 90 | status: cancelled

8. Events heard by a listener, and the money kept
   ORD-0001: -         -> new
   ORD-0002: -         -> new
   ORD-0001: new       -> paid
   ORD-0001: paid      -> shipped
   ORD-0001: shipped   -> delivered
   ORD-0002: new       -> paid
   ORD-0002: paid      -> cancelled
   revenue: 87.91 | delivered orders: 1
```

## What happens when you run it

1. `make_shop` builds a catalog of four products and a service with three discount strategies and one shipping strategy.
2. Asha (a **gold** customer) buys 10 cables and a keyboard. The pricing engine asks each discount strategy "how much do you take off?":
   - the **bulk** rule takes 10% off the cable line, because there are 10 of them;
   - the **loyalty** rule takes 10% of the subtotal, because she is gold;
   - the **coupon** takes 5.00 off, because the subtotal passes 50.00.

   Each rule looks at the **original** prices, so the order the rules are listed in does not change the answer. Their total is capped at the subtotal.
3. Ravi's small basket is under the free-shipping line, so delivery is charged. Asha's is over it, so it is free. Shipping is decided on what is left **after** the discounts.
4. Placing an order **reserves** stock. Asking for more than exists raises `InsufficientStock`, and because `reserve` checks every item before it takes any, nothing is taken, no order is created and no number is used.
5. `pay` checks the amount against the quote. Then `ship` and `deliver` walk the order along the allowed moves, and `history` records each status.
6. Wrong moves are refused with `InvalidTransition`, and a wrong payment with `PaymentMismatch`. In both cases the order is untouched.
7. `cancel` on a paid order returns its total as a refund and puts the stock back.
8. The listener (just `events.append`) heard every change in order.

## Strategies: why not an `if` chain?

| With an `if`/`elif` chain | With strategies |
|---|---|
| Every new discount edits `price_order` | A new discount is a new small class |
| Rules are hard to test alone | Each rule is tested alone, then together |
| The order of the `if`s hides business rules | The order is a visible list passed in |
| One long function | Each class has one job |

Python does not need a base class or an interface for this. Any object with the right method works (this is called **duck typing**), and a plain function would work too.

## The state machine

```
NEW ──pay──▶ PAID ──ship──▶ SHIPPED ──deliver──▶ DELIVERED
 │            │
 └─cancel─────┴──▶ CANCELLED
```

The picture is the dictionary `ALLOWED`. Because it is data, `test_lifecycle.py` can take **all 20 pairs** of statuses (every status to every status except `NEW`, which nothing returns to) and check the rule for each one, instead of someone guessing which cases matter.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `@dataclass(frozen=True)` | A class that is mostly data. `frozen` makes instances read-only and hashable. |
| `__post_init__` | Runs right after the generated `__init__`: the place to validate. |
| `field(default_factory=list)` | A fresh list for each object (a plain `= []` would be shared by all). |
| `Enum` | A fixed set of named values. `Status.NEW is Status.NEW`, and a typo is an `AttributeError`. |
| `frozenset` | A set that cannot change, so the `ALLOWED` table cannot be altered by accident. |
| `a, b = b, c` style updates | Not used here: statuses change in one place only, `_move`. |
| `(cents * percent + 50) // 100` | Half-up rounding with integers: add half of the divisor, then divide. |
| `raise ... from None` | Replace a `KeyError` with a clearer shop error. |
| `# noqa: BLE001` | Tells the linter that catching `Exception` is on purpose here. |
| `pytest.mark.parametrize(..., ids=...)` | One test body run for many inputs, each with its own name in the report. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Make `reserve` take stock as it checks | A failed order leaves some items reserved, and the all-or-nothing tests fail |
| Look prices up from the catalog at payment time | The price-snapshot test fails |
| Skip `release` in `cancel` | Stock leaks away, and the cancellation tests fail |
| Remove the cap in `price_order` | A pile of coupons gives a negative total |
| Add `Status.NEW` to the targets of `PAID` | The "no status leads back to new" test fails |
| Use `round()` for percentages | `round()` sends exact halves to the even number, so 10% of 5 cents becomes 0 instead of 1, and the rounding tests fail |

## Common mistakes

| Mistake | What you see |
|---|---|
| `items=[]` as a mutable default argument | One list shared by every call |
| Storing prices as floats | Totals such as `59.989999999` |
| Setting `order.status = ...` from outside | Skipped steps and no events |
| A listener that raises | Without protection, a failed email would cancel a sale |
| Checking stock in the web layer only | Two requests at once sell the last item twice |
| Testing only the happy path | The bugs live in the 20 moves that must be refused |

## Tests

115 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_models.py` | Validation of products and customers, frozen dataclasses and the shape of the transition table. |
| `test_pricing.py` | Half-up rounding, each strategy alone, stacking, the cap at zero, and shipping decided after discounts. |
| `test_catalog.py` | Stock, all-or-nothing reservation, bad quantities and unknown products. |
| `test_lifecycle.py` | All 20 pairs of statuses, payments, cancellation and refunds, stock, price snapshots and revenue. |
| `test_events.py` | What listeners hear, what they do not hear, and a broken listener. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 19 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (115 tests) and `./run.sh --solutions` passes (19 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 49, Employee Management System, adds create, read, update and delete on a real data store, with dates and a full test suite.
