# 27 · Payment Methods

**Phase 03 · Professional Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: polymorphism, abstract base classes (`abc`), `@abstractmethod`, abstract properties, the template-method pattern, duck typing, `NotImplemented`-style contracts, a family of classes behind one interface.

---

## The problem

An online shop accepts cards, UPI, a wallet, and cash on delivery. The checkout code should not care which one the customer picked: it should say "pay this amount" and each method should do it in its own way. That is **polymorphism**: many classes, one way to call them.

To make it a promise instead of a hope, this program uses an **abstract base class**. `PaymentMethod` says "every payment method must have a `name` and a `charge` method" and refuses to be created without them. A shared `process` method checks the amount, adds the fee, charges, and returns a receipt, and only the parts that differ are left to the subclasses.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-27.svg"><img alt="Flow of Program 27, Payment Methods, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-27.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A shop till with one card reader slot: whatever you plug in must offer the same two buttons, so the cashier never needs to know what is behind them. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | ABCs enforce an interface at instantiation time through __abstractmethods__. The template-method pattern fixes an algorithm in the base class and defers steps to subclasses. Duck typing relies on behaviour, not inheritance, so ABCs and protocols document contracts without being required. |

<details>
<summary>Text version of the flow</summary>

1. **An amount and a payment method** (input): Any object that answers process(amount). (`main.py`)
2. **The contract is checked early** (check): A subclass missing name or charge cannot even be created. (`payments.py`)
3. **process runs the fixed steps** (work): validate, then fee, then charge, then a Receipt: the template method. (`payments.py`)
4. **Each class fills in its own part** (store): A card adds 2% and a limit, UPI and wallet check a balance, cash adds a flat fee. (`payments.py`)
5. **A receipt, or a PaymentError** (result): The checkout loop tries methods in order and never asks what kind each is. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Five ways to pay, a checkout that tries them in order, and the errors the base class gives. |
| 2 | [`src/payments.py`](src/payments.py) | Read `PaymentMethod` first, especially `process`, then each subclass. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_payments.py`](tests/test_payments.py) | Contract tests: one set of checks that every payment method must pass. |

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
One call, four behaviours: process(1000)
   card ending 4417         Receipt(method='card ending 4417', amount=1000, fee=20, total=1020)
   UPI asha@okbank          Receipt(method='UPI asha@okbank', amount=1000, fee=0, total=1000)
   wallet                   refused: the wallet has too little balance
   cash on delivery         Receipt(method='cash on delivery', amount=1000, fee=40, total=1040)

State after that: card spent 1020 | UPI balance 200 | wallet 300
Fees for 1000: {'card ending 4417': 20, 'UPI asha@okbank': 0, 'wallet': 0, 'cash on delivery': 40}

Checkout for 2000, trying methods in order:
   failed: wallet: the wallet has too little balance
   failed: UPI asha@okbank: UPI asha@okbank has too little balance
   paid with: card ending 4417 | total 2040

Duck typing: a Voucher is not a PaymentMethod...
   isinstance(voucher, PaymentMethod): False
   ...but the checkout accepts it: Receipt(method='voucher DIWALI', amount=300, fee=0, total=300)

What the contract refuses:
   PaymentMethod()        -> TypeError
   CreditCard('12', 100)  -> ValueError
   UPI('no-at-sign', 0)   -> ValueError
   process(0    ) -> the amount must be more than zero
   process(-50  ) -> the amount must be more than zero
   process(99.5 ) -> the amount must be a whole number of rupees
   process(True ) -> the amount must be a whole number of rupees

Abstract members of PaymentMethod: ['charge', 'name']
All four are PaymentMethods: True
```

## What happens when you run it

1. `PaymentMethod` inherits from `ABC` and has two `@abstractmethod`s, `name` and `charge`. Python records them in `__abstractmethods__`. Any attempt to create an object from a class that still has abstract methods fails with `TypeError`.
2. `CreditCard`, `UPI`, `Wallet` and `CashOnDelivery` each define both, so they can be created.
3. `method.process(1000)` is **written once**, in the base class. It validates the amount, asks the object for its `fee`, adds it, asks it to `charge`, and returns a `Receipt`. The parts that differ are the object's own `fee` and `charge`.
4. `pay_first_that_works` loops over methods and calls `process`. It never uses `isinstance`. A new payment method works with it the moment the class exists.
5. `Voucher` does **not** inherit from `PaymentMethod`, yet the checkout accepts it, because it has `process`. That is duck typing.

## Three words that are easy to mix up

| Word | Meaning | In this program |
|---|---|---|
| **Inheritance** | A child class reuses a parent's code | `CreditCard(PaymentMethod)` |
| **Polymorphism** | The same call does different things for different objects | `method.process(1000)` |
| **Abstraction** | Saying *what* must be done without saying *how* | `charge()` is declared, not written, in the base |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `from abc import ABC, abstractmethod` | The tools for abstract classes. |
| `class PaymentMethod(ABC):` | A class that may contain abstract methods. |
| `@abstractmethod` | "Every concrete subclass must provide this." |
| `@property` then `@abstractmethod` | An abstract read-only attribute. Put `@property` outermost. |
| `__abstractmethods__` | The names still to be implemented. Empty for a class that can be created. |
| `process` calling `self.charge(...)` | Python picks `charge` from the **actual** object's class. |
| `Receipt = namedtuple(...)` | A small record with named fields (Program 14). |
| `isinstance(amount, bool)` | `True` counts as an `int` in Python, so a bool must be excluded by name. |
| `amount * 2 // 100` | 2%, as integer arithmetic. |
| `last4` only | Only the last four digits are kept. A real program must never store a full card number. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `charge` from `Wallet` | `Wallet(100)` raises `TypeError: Can't instantiate abstract class Wallet ...`. |
| Remove `ABC` from `PaymentMethod` | Nothing is enforced any more, and `PaymentMethod()` is allowed. `test_the_base_class_cannot_be_created` fails. |
| Put `self.charge(total)` before `self.validate(amount)` | A bad amount might be charged before it is checked. The contract tests fail. |
| Add a new method class | `pay_first_that_works` and `total_fees` need no change. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Creating the abstract class | `TypeError: Can't instantiate abstract class PaymentMethod without an implementation for abstract method 'charge'` |
| A subclass that forgets one method | The same error, naming the missing ones |
| `@abstractmethod` without `ABC` | No error, no enforcement |
| Using `isinstance` checks in the checkout | Works today, breaks for every new class you add |
| Checking `type(x) == ...` | Breaks as soon as someone makes a subclass |

## Tests

23 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `ContractTest` | The same checks for every method: it is a PaymentMethod, has a name, returns a receipt that adds up, refuses bad amounts and has no negative fee. |
| `AbstractTest` | The base class and an incomplete subclass cannot be created, a complete one can, and the abstract names. |
| `EachMethodTest` | Card fee rounding and limit, card digits, UPI balance and id format, wallet, cash on delivery and refusals leaving balances alone. |
| `CheckoutTest` | First that works, no failures, all fail, no methods, duck typing and `total_fees` changing nothing. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 3, 4, 5, with 5 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (23 tests) and `./run.sh --solutions` passes (5 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 28, Project Setup with Virtual Environments, closes the phase: your own code, in its own folder, with its own packages and a repeatable setup.
