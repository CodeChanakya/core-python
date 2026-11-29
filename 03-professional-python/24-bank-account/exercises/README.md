# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Open an account with a minimum of 500 and try to withdraw so that the balance would fall below it. Read the error message.

<details>
<summary>Hint 1</summary>

`available` is balance minus minimum.

</details>

## 2. Beginner

Add a `close()` method that returns the balance and sets it to zero. Write the test first.

<details>
<summary>Hint 1</summary>

Record it in the history too.

</details>

## 3. Intermediate

Write `total_balance(accounts)` for a list of accounts.

<details>
<summary>Hint 1</summary>

`sum(account.balance for account in accounts)`.

</details>

## 4. Intermediate

Write `richest(accounts)` that returns `None` for an empty list.

<details>
<summary>Hint 1</summary>

Decide what a tie should do, then write the test.

</details>

## 5. Intermediate

Write a subclass `SavingsAccount` that allows only a fixed number of withdrawals. Call `super().withdraw(...)` for the real work.

<details>
<summary>Hint 1</summary>

Program 26 explains inheritance in full. Read the solution after trying.

</details>

## 6. Challenge

Add `__lt__` so that `sorted(accounts)` orders accounts by balance. Why must `__eq__` and `__lt__` agree?

<details>
<summary>Hint 1</summary>

`def __lt__(self, other): return self._balance < other._balance`.

</details>

---

A worked answer to exercises 3, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
