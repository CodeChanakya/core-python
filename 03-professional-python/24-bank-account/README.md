# 24 · Bank Account

**Phase 03 · Professional Python** &nbsp;|&nbsp; **Level:** Intermediate &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `class`, `__init__`, `self`, instance and class attributes, methods, `@property`, `__str__` and `__repr__`, `@classmethod`, `@staticmethod`, protecting data with rules, a custom exception with data.

---

## The problem

A bank balance is a number, but a number alone is not safe. Nothing stops code from setting it to -50,000 or from withdrawing money that is not there. A **class** bundles the data (the balance) with the actions that are allowed on it (deposit, withdraw, transfer), and makes sure every action follows the rules.

The Bank Account is your first class. Each account knows its owner, its balance, a minimum it must keep, and a history of what happened. You can deposit, withdraw, transfer between accounts and print a statement, and the account refuses anything that would break its rules.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-24.svg"><img alt="Flow of Program 24, Bank Account, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-24.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A bank counter with a clerk behind glass: you cannot reach the vault, you hand over a slip, and the clerk checks the rules before touching any money. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | A class defines attributes and methods; __init__ initialises each instance, and self is the instance passed as the first argument. Class attributes are shared, instance attributes are not. Properties expose read-only state; encapsulation keeps invariants in one place. |

<details>
<summary>Text version of the flow</summary>

1. **BankAccount("Asha", 1000)** (input): The class is the blueprint, and each call builds one object from it. (`main.py`)
2. **__init__ sets up the object** (work): self.owner, self._balance and a fresh self._history belong to this one account. (`account.py`)
3. **Methods check before they change** (check): deposit and withdraw refuse a bad amount, and withdraw also protects the minimum. (`account.py`)
4. **Read-only balance** (store): A property lets everyone read it; nothing can assign to it directly. (`account.py`)
5. **Statements and clear errors** (result): str for people, repr for programmers, and an error that carries its numbers. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Opens three accounts and runs a day of transactions. |
| 2 | [`src/account.py`](src/account.py) | Read `__init__` first, then `deposit`, `withdraw` and `transfer_to`. |
| 3 | [`expected-output.txt`](expected-output.txt) | What a correct run prints. |
| 4 | [`tests/test_account.py`](tests/test_account.py) | Rules, errors, history and the difference between `__str__` and `__repr__`. |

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
print(account): Asha: 1000.00
repr(account) : BankAccount('Bilal', 250, minimum=100)
In a list     : [BankAccount('Asha', 1000, minimum=0), BankAccount('Chitra', 75.5, minimum=0)]
Bank name     : CodeChanakya Bank | same for all: True
Accounts opened: 3

deposit 500   -> 1500
withdraw 200  -> 1300
bilal can withdraw at most 150 (minimum is 100 )
Refused: cannot withdraw 200.00: only 150.00 available
   needed 200 but available 150
deposit(0) refused: the amount must be more than zero
deposit(-5) refused: the amount must be more than zero
deposit('100') refused: the amount must be more than zero

After Asha pays Chitra 300: Asha: 1000.00 | Chitra: 375.50
Chitra cannot send 5000. Bilal still has 250
Interest at 5% on Asha: 50.0

Asha's statement:
   deposit      500.00     1500.00
   withdraw     200.00     1300.00
   withdraw     300.00     1000.00
   deposit       50.00     1050.00
   balance                 1050.00

Reading is allowed, writing is not:
   asha.balance = 1050.0
   asha.balance = 1000000 -> AttributeError
Equal accounts compare equal: True
Different objects, though: False
```

## What happens when you run it

1. `BankAccount("Asha", 1000)` creates an empty object, then calls `__init__` with that object as `self`, "Asha" as `owner` and 1000 as `balance`. The method stores them as **instance attributes**.
2. `asha.deposit(500)` is the same as `BankAccount.deposit(asha, 500)`. Inside, `self` **is** `asha`.
3. `bilal.withdraw(200)` is refused: `bilal.available` is 150 (250 minus a minimum of 100). The error carries `needed` and `available`, so a caller can show them or react.
4. `asha.transfer_to(chitra, 300)` calls `withdraw` first. If that raises, `deposit` never runs, so money is never lost halfway.
5. `print(asha)` uses `__str__`. A list of accounts uses `__repr__` for each item.
6. `asha.balance = 1_000_000` fails because `balance` is a property with no setter.

## Class and object

| | Class | Object (instance) |
|---|---|---|
| What it is | A blueprint | One thing built from the blueprint |
| Example | `BankAccount` | `asha`, `bilal` |
| Holds | Shared things: the bank name, the methods | Its own values: owner, balance, history |
| Made by | `class BankAccount:` | `BankAccount("Asha", 1000)` |

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `class BankAccount:` | Define a new kind of object. Class names use `CapitalWords`. |
| `def __init__(self, ...)` | The setup method. Runs once for each new object. |
| `self` | The object the method is working on. Always the first parameter of a method. |
| `self.owner = ...` | Create or change an attribute of this object. |
| `bank_name = "..."` in the class body | A class attribute, shared by all objects. |
| `_balance` | A leading underscore: "internal, please use the methods". Python does not enforce it. |
| `@property` | A method that is read like an attribute: `account.balance`, no brackets. |
| `@staticmethod` | A function that lives in the class but needs neither `self` nor `cls`. |
| `@classmethod` | A method that receives the **class** (`cls`), used for alternative constructors such as `from_text`. |
| `__str__` / `__repr__` | How the object turns into text: for users / for developers. |
| `__eq__` | What `==` means for these objects. |
| `super().__init__(...)` | Call the parent class. Used in the exception class here; Program 26 uses it fully. |
| `isinstance(x, BankAccount)` | True if `x` is a `BankAccount` (or a subclass of it). |

## What changes if you change the code

| Change | What happens |
|---|---|
| `self._history = []` to a class-level `history = []` | All accounts share one history. `test_accounts_do_not_share_their_history` fails. |
| Make `balance` a plain attribute | Anyone can set it to anything. The rules in `withdraw` can be bypassed. |
| Remove the `if amount > self.available` check | Accounts can go negative. The overdraft tests fail. |
| Do the deposit before the withdrawal in `transfer_to` | A failed withdrawal would leave money created from nothing. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Forgetting `self` in a method | `TypeError: Account.deposit() takes 1 positional argument but 2 were given` |
| Forgetting `self.` before an attribute | `NameError`, or a local variable that vanishes |
| A list or dict on the class | Shared by every object, silently |
| `account.deposit` without brackets | Nothing happens; you only looked at the method |
| Setting a read-only property | `AttributeError: property 'balance' of 'Account' object has no setter` |

## Tests

27 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `OpeningTest` | A new account, a default balance, a trimmed owner, an empty owner, below the minimum, separate histories and the class counter. |
| `DepositWithdrawTest` | Deposit and withdraw, everything, an overdraft leaving the balance alone, the minimum, the error data, bad amounts, pennies, interest and zero interest. |
| `TransferTest` | A transfer, a failed transfer changing nothing, and a transfer to yourself. |
| `DescribeTest` | `str` and `repr`, no direct setting of the balance, equality, the statement, `from_text` and the static helper. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 3, 4, 5, with 4 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (27 tests) and `./run.sh --solutions` passes (4 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 25, Employee and Department, shows objects that hold other objects, the second big idea in object-oriented design.
