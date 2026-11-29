# 10 · ATM Menu Simulation

**Phase 01 · Fundamentals** &nbsp;|&nbsp; **Level:** Beginner &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `input()`, the menu loop, `while`, `break`, validating what a person types, `try` / `except`, passing the input and output functions in so a program can be tested, `EOFError`.

---

## The problem

An ATM is the classic first interactive program: show a menu, read a choice, do the thing, show the menu again, until the person says stop. It looks easy until real people use it. They type letters where numbers go, press Enter on an empty line, ask for 150 when only multiples of 100 are allowed, or get the PIN wrong three times.

This program does all of that, and it is built so that it can be tested without a person at the keyboard. The functions that read and write are passed in as parameters. A test hands in a script of typed lines and checks everything the ATM prints. That one idea is why this program ends Phase 1.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-10.svg"><img alt="Flow of Program 10, ATM Menu Simulation, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-10.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A cash machine in a wall: ask for the PIN, show the menu, do what was asked, show the menu again, and stop only when the person says so. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | read and write are injected, so the loop is testable without a terminal. EOFError ends the session cleanly, and errors use ValueError with user-facing messages and from None. |

<details>
<summary>Text version of the flow</summary>

1. **The PIN and the menu choice** (input): input() reads each line as text. With a file on stdin it reads the lines of the file. (`main.py`)
2. **Check the PIN, three tries** (check): A for loop gives three goes, and a third failure blocks the card. (`atm.py`)
3. **Validate each amount** (check): int() must work, the amount must be positive, in hundreds, under the limit and covered by the balance. (`atm.py`)
4. **Update the balance and loop** (work): A while True loop shows the menu again until the person chooses 4 or the input ends. (`atm.py`)
5. **A full conversation** (result): Prompts, the typed lines echoed, and a clear message after every action. (`expected-output.txt`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Four lines. It hands the real `input` and `print` to the ATM. |
| 2 | [`src/atm.py`](src/atm.py) | The rules, then the menu loop. Read `run_atm` last. |
| 3 | [`sample-input.txt`](sample-input.txt) | A script of what a user types, used by `./run.sh --check`. |
| 4 | [`expected-output.txt`](expected-output.txt) | The whole conversation that script produces. |
| 5 | [`tests/test_atm.py`](tests/test_atm.py) | Conversations written as lists of typed lines. |

## Run it

You need Python 3.12 or newer. Check with `python3 --version` (on Windows, `py --version`).

```bash
./run.sh              # run the program
./run.sh --check      # run it, then compare with expected-output.txt
./run.sh --test        # run the unit tests
```

Without the script, it is one command:

```bash
python3 src/main.py < sample-input.txt
```

On Windows without Git Bash, use `py src\main.py`.

Expected output:

```text
Enter your PIN: 1111
Wrong PIN. 2 tries left.
Enter your PIN: 4321

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 1
Balance: 10,000

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 2
Amount: abc
Sorry: Please type a whole number, such as 500.

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 2
Amount: 2500
Deposited 2,500. New balance: 12,500

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 3
Amount: 150
Sorry: Amounts must be in multiples of 100.

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 3
Amount: 30000
Sorry: One withdrawal can be at most 10,000.

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 3
Amount: 1200
Withdrew 1,200. New balance: 11,300

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 1
Balance: 11,300

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 7
'7' is not on the menu. Please type 1, 2, 3 or 4.

=== ATM ===
1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option: 4
Thank you. Goodbye.
```

## What happens when you run it

1. `main.py` hands the real `input` and `print` to `run_atm`. When the lines come from a file, `sys.stdin.isatty()` is false, so `echo=True` and the typed lines are printed back.
2. `check_pin` loops over `range(1, MAX_PIN_TRIES + 1)`: three goes. A correct PIN returns `True` at once. A wrong one prints how many tries are left.
3. `while True:` shows the menu, reads a choice, and acts on it. The only ways out are `break` statements: the user chose 4, or the input ended.
4. A deposit or withdrawal reads an amount, and runs it through `parse_amount` and then `deposit` or `withdraw`. If any raises `ValueError`, the `except` block prints the message and the loop carries on. The balance has not changed, because the assignment never happened.

### Why `read` and `write` are parameters

A function that calls `input()` and `print()` directly can only be tested by a person. A function that is *given* them can be tested by a list:

```python
lines = iter(["4321", "1", "4"])
run_atm(lambda prompt: next(lines), shown.append)
```

The same code serves the real keyboard and the test. That pattern, passing in what a function depends on, comes back in Program 42 as *dependency injection*.

## Every symbol, one by one

```python
while True:
    ...
    if choice == "4":
        break
```

| Piece | Meaning |
|---|---|
| `while True:` | Repeat for ever, until something inside says stop. |
| `break` | Leave the loop now. |
| `continue` | (Not used here.) Skip to the next turn. |

```python
raise ValueError("Please type a whole number, such as 500.") from None
```

| Piece | Meaning |
|---|---|
| `raise` | Stop here and signal a problem. |
| `ValueError(...)` | The kind of problem, with a message a person can read. |
| `from None` | Hide the earlier, technical error (`invalid literal for int()`) so the person only sees ours. |

```python
write(f"Wrong PIN. {left} {'try' if left == 1 else 'tries'} left." if left else "Wrong PIN. Card blocked.")
```

| Piece | Meaning |
|---|---|
| `a if condition else b` | A choice in one line. |
| `{'try' if left == 1 else 'tries'}` | Inside an f-string, so "1 try left" and "2 tries left" are both right. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `.strip()` in `ask` | `" 1 "` is "not on the menu". The stray-spaces test fails. |
| Remove the `except EOFError` | A script that ends early crashes with a traceback. Three tests fail. |
| Convert `choice` with `int()` | Typing `abc` crashes the menu. Comparing text with text needs no conversion. |
| Change `amount % WITHDRAW_STEP != 0` to `== 0` | Only amounts that are *not* multiples of 100 would be accepted. The rules tests fail at once. |
| Run with `./run.sh` and no input redirect | You play the ATM yourself at the keyboard. |

## Common mistakes

| Mistake | What you see |
|---|---|
| Using `input()` as a number | `TypeError`, or text repeated by `*` |
| A `while` loop with no way out | The program hangs. Press Ctrl+C. |
| Catching `Exception` where only `ValueError` is expected | Real bugs are hidden behind "Sorry" messages |
| Reading input inside the rules | Impossible to test without a person |
| Forgetting that Ctrl+D (Ctrl+Z on Windows) ends the input | `EOFError` in the middle of the program |

## Tests

25 tests, written with `unittest` from the standard library, so nothing needs installing.

| Class | What it proves |
|---|---|
| `ParseAmountTest` | Plain numbers, spaces, words, decimals, empty, zero, negative, and a message that hides Python's own error. |
| `RulesTest` | Deposit, withdraw, the whole balance, not in hundreds, over the limit, exactly the limit, and more than the balance. |
| `ConversationTest` | Exit, balance, deposit then withdraw, refusals that leave the balance alone, text for a number, an unknown choice, an empty line and stray spaces. |
| `PinTest` | A wrong PIN then the right one, and three wrong ones blocking the card. |
| `InputEndsTest` | Input ending at the PIN, at the menu and at an amount. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 4, 6, with 6 tests. Try them first.

## Verification

Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (25 tests) and `./run.sh --solutions` passes (6 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Phase 2 begins with Program 11, the Grade Calculator, where programs start to make decisions.
