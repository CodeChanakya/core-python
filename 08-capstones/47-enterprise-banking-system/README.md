# 47 · Enterprise Banking System

**Phase 08 · Capstones** &nbsp;|&nbsp; **Level:** Advanced &nbsp;|&nbsp; **Python:** 3.12 or newer

Concepts: `sqlite3`, schemas with `CHECK` and foreign keys, parameterised SQL, transactions with `with conn:` (commit or rollback), money as integer cents and `Decimal` parsing, a ledger that must always add up, custom exception hierarchies, an audit that proves the books balance, and a test suite that attacks the transaction code on purpose.

---

## The problem

A bank has one rule above all the others: **money never appears and never disappears**. A transfer takes money from one account and puts it in another, and if anything goes wrong in the middle, it must be as if the transfer never began.

This capstone is a small bank on top of **SQLite**, the database that ships inside Python. It keeps accounts and an append-only **ledger** (one row for every change of every balance). Deposits, withdrawals and transfers run inside **transactions**, so a failure rolls everything back. Amounts are whole **cents**, never floats. An **audit** re-adds the whole ledger and checks it against the balances. The tests attack the code on purpose: a transfer that dies halfway, an overdraft, a closed account, text that tries to inject SQL, and a few hundred random operations with the audit run at the end.

<!--flow-->
## The flow at a glance

<p align="center"><a href="../../docs/flows/program-47.svg"><img alt="Flow of Program 47, Enterprise Banking System, in 5 steps. The steps are listed in text below the picture." src="../../docs/flows/program-47.svg" width="760"></a></p>

| If you are | Read it like this |
|---|---|
| New to coding | A cashier behind a glass screen with a ledger book. Every deal is written in the book. If the cashier is interrupted halfway through a transfer, the whole page is torn out and the money is back where it was. |
| Learning | Follow the numbered cards from top to bottom. Open the file named on each card, run the program, and match its output to the last card. |
| Experienced | SQLite gives atomic transactions: in Python's sqlite3, a DML statement opens a transaction, and with conn: commits on success or rolls back on an exception. The guarded UPDATE ... WHERE balance_cents >= ? makes check-and-change one statement, CHECK and FOREIGN KEY constraints are a second line of defence inside the database, and an audit that recomputes balances from the ledger gives a test oracle that is independent of the code under test. |

<details>
<summary>Text version of the flow</summary>

1. **Text and ids** (input): An amount like "12.50" and the numbers of two accounts. (`src/bank/money.py`)
2. **Check before touching** (check): Amounts, accounts that exist and are open, the same account twice. (`src/bank/service.py`)
3. **One transaction** (work): Guarded debit, ledger line, credit, ledger line, all inside with conn:. (`src/bank/service.py`)
4. **The ledger** (store): Every change of every balance is a row that is never edited. (`src/bank/db.py`)
5. **Audit and statement** (result): The audit adds the ledger up again and lists any difference. (`tests/test_audit.py`)

</details>
<!--/flow-->

## Read in this order

| Step | File | What to look for |
|---|---|---|
| 1 | [`src/main.py`](src/main.py) | Eight demos: accounts, a transfer, a transfer that fails and rolls back, the audit, SQL safety and a file that survives a restart. |
| 2 | [`src/bank/money.py`](src/bank/money.py) | Parsing "12.50" into 1250 cents without a float. |
| 3 | [`src/bank/db.py`](src/bank/db.py) | The schema. The database itself refuses a negative balance. |
| 4 | [`src/bank/service.py`](src/bank/service.py) | The `Bank` class: every change is one transaction. |
| 5 | [`src/bank/errors.py`](src/bank/errors.py) | One base exception and five specific ones. |
| 6 | [`tests/test_atomicity.py`](tests/test_atomicity.py) | A trigger that fails the second half of a transfer, to prove the first half is undone. |
| 7 | [`tests/test_audit.py`](tests/test_audit.py) | Random operations, then the audit. |
| 8 | [`broken/`](broken/) | Float money, SQL built with an f-string, and a transfer without a transaction. |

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
1. Money is cents, and text is parsed without a float
   parse_amount('12.50'   ) = 1250
   parse_amount('7'       ) = 700
   parse_amount('1,234.5' ) = 123450
   parse_amount('0.05'    ) = 5
   parse_amount('12.345'  ) refused: amount has more than 2 decimal places
   parse_amount('-3'      ) refused: amount must be more than zero
   parse_amount('abc'     ) refused: 'abc' is not an amount
   format_cents(123456789) = 1,234,567.89

2. Open accounts, deposit, withdraw
   Asha's account: 1 | Ravi's account: 2
   deposit 25.50 into Asha's: 125.50
   withdraw 10.00 from Asha's: 115.50

3. A transfer
   Asha now has 75.50 and Ravi has 40.00
   money in the bank: 115.50

4. Things that must fail, and what is left behind
   overdraw Ravi by 1.00   -> InsufficientFunds: account 2 has 4000 cents, 4100 wanted
   transfer to account 99  -> AccountNotFound: account 99 does not exist
   transfer to yourself    -> SameAccount: cannot transfer to the same account
   balances unchanged: 75.50 40.00

5. A transfer that dies halfway is undone completely
   the second half failed: disk full
   Asha's balance, Ravi's balance and Asha's history length are the same as before: True

6. The audit re-adds the whole ledger
   problems found: []
   after someone edits a balance by hand:
    - account 2: balance 4500 but the ledger adds up to 4000
    - account 2: last ledger line says 4000, balance is 4500

7. A statement, and text that tries to inject SQL
Statement for account 2, owner Ravi
  open                0.00        0.00
  transfer_in        40.00       40.00 (with 1)
  balance: 40.00
   the owner is stored as plain text: Robert'); DROP TABLE accounts;--
   the accounts table is still there: 3 accounts

8. A file database survives a restart
   after reopening, Meera has: 250.00
   audit: []
   (error details: wanted 1000000000 cents)
```

## What happens when you run it

1. `parse_amount` turns text into cents with `Decimal`. `"12.345"`, `"-3"` and `"abc"` are refused, and `"1,234.5"` is accepted as 123450 cents.
2. `connect()` makes an in-memory SQLite database with two tables: `accounts` (one row per account) and `ledger` (one row per change). The schema carries rules: a balance cannot be negative, a status is `open` or `closed`, and a ledger line must point at a real account.
3. `open_account`, `deposit` and `withdraw` each run inside `with self.conn:`. A ledger line records the change and the **balance after it**.
4. `transfer` checks both accounts, takes the money with a guarded `UPDATE`, writes the debit line, adds the money to the target and writes the credit line. All of that is one transaction.
5. In section 4 four things go wrong on purpose (overdraft, missing account, same account). Each raises a `BankError`, and the balances are unchanged afterwards.
6. In section 5 a **trigger** (a rule stored in the database) makes the credit's ledger line fail. By then the debit has already been done in memory, and `with self.conn:` rolls it back. The balances **and** the history are as they were.
7. `audit()` re-adds every account's ledger and compares it with the balance. In section 6 someone edits a balance by hand, and the audit names the account.
8. Section 7 stores an owner called `Robert'); DROP TABLE accounts;--`. Because every value goes in through a `?` placeholder, it is only text.
9. Section 8 writes a database file, closes it, reopens it and finds the money.

## Every symbol, one by one

| Piece | Meaning |
|---|---|
| `sqlite3.connect(path)` | Open a database file, or `":memory:"` for one that vanishes when closed. |
| `conn.row_factory = sqlite3.Row` | Rows can be read as `row["balance_cents"]` as well as `row[1]`. |
| `PRAGMA foreign_keys = ON` | SQLite ignores `REFERENCES` unless this is set on each connection. |
| `CHECK (balance_cents >= 0)` | A rule the database enforces on every write, whatever the Python code does. |
| `with conn:` | Commit at the end of the block, or roll back if an exception leaves it. It does **not** close the connection. |
| `?` and `(values,)` | A placeholder and its value. The value never becomes SQL. |
| `cursor.rowcount` | How many rows the last `UPDATE` changed. Here it says whether the guarded update found enough money. |
| `cursor.lastrowid` | The id the database gave to the row just inserted. |
| `@dataclass(frozen=True)` | `Entry` is a read-only record of one ledger line. |
| `raise ... from None` | Hide the low-level error that caused this one. |
| `CREATE TRIGGER` | A rule that runs inside the database when a row is inserted. The tests use one to make a step fail on purpose. |

## Why cents, and why a ledger?

| Choice | Reason |
|---|---|
| Integer cents | Integers are exact. `0.1 + 0.2` is not `0.3` for a float. |
| `Decimal` only for parsing | Text is read once, exactly, and turned into an `int` at the edge. |
| An append-only ledger | The history can explain every balance. Nothing is ever edited, so nothing can be quietly hidden. |
| `balance_after` in each line | A single line tells you the balance at that moment, without adding up the past. |
| An audit | A second, independent way to arrive at the same numbers. If they ever disagree, something is wrong. |

## What changes if you change the code

| Change | What happens |
|---|---|
| Remove `with self.conn:` from `transfer` | The failed transfer from section 5 leaves the debit committed, and the atomicity tests fail |
| Remove `AND balance_cents >= ?` from `_take` | An overdraft is stopped only by the database `CHECK`, so you get a raw `IntegrityError` instead of `InsufficientFunds` |
| Build the owner insert with an f-string | `O'Brien` breaks the SQL, and a hostile name changes what the SQL means |
| Skip `PRAGMA foreign_keys = ON` | The test for a ledger line with a missing account fails: SQLite accepts it |
| Store money as a float | Totals drift, and the audit finds differences |
| Skip the ledger line in `deposit` | Balance and ledger disagree, and the audit reports the account |

## Common mistakes

| Mistake | What you see |
|---|---|
| Believing `with conn:` closes the connection | The file stays open, and a later reopen can fail on Windows |
| Checking the balance in Python, then updating | Two writers can both pass the check. Put the check in the `UPDATE` |
| Forgetting `PRAGMA foreign_keys` | Rows that point at nothing |
| Using `conn.executescript` for data changes | It commits first, outside your transaction |
| Catching `Exception` around a transfer and carrying on | The error is hidden and nobody knows the money did not move |
| Pasting user text into SQL | Wrong answers at best, stolen data at worst |

## Tests

140 tests, written with `pytest`. Install it once with `python3 -m pip install -r requirements-dev.txt` from the repo root.

| Test group | What it proves |
|---|---|
| `test_money.py` | Parsing and formatting money: valid text, every kind of bad text, the float trap and a round trip. |
| `test_accounts.py` | Open, deposit, withdraw, fee, transfer and close, with every refusal and what each refusal leaves behind. |
| `test_atomicity.py` | A trigger fails the second half of an operation, and the tests prove the whole thing was undone. The database refuses bad rows by itself. |
| `test_audit.py` | The audit finds hand edits and deleted lines. Six random runs of 300 operations keep the books balanced. |
| `test_statement_and_sql.py` | The statement text, hostile owner names and notes, and a file database reopened. |

Run them with `./run.sh --test`. A good habit: change one line of the code on purpose and watch which test notices.

## Practice

- [`exercises/`](exercises/README.md) has six tasks: three beginner, two intermediate, one challenge, each with hints.
- [`broken/`](broken/README.md) has three files with one mistake each, and the real message each one prints.
- [`solutions/`](solutions/README.md) answers exercises 2, 3, 5, with 14 tests. Try them first.

## Verification

Tools used: pytest 9.1.1. Run with Python 3.12 and Python 3.13 on Linux. `./run.sh --check` passes on both, `./run.sh --test` passes (140 tests) and `./run.sh --solutions` passes (14 tests). Not yet run on Windows or macOS; the GitHub Actions run covers Linux on 3.12 and 3.13.

## Next

Program 48, E-commerce Order Management, uses dataclasses, the strategy pattern for pricing rules, and a test suite that covers the whole order life cycle.
