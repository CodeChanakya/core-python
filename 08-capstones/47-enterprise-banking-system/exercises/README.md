# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. In section 5 the second half of a transfer fails. Explain, in your own words, why the audit and the balances are still fine, and which line of `service.py` makes that true.

<details>
<summary>Hint 1</summary>

Look at `with self.conn:` and what happens when an exception leaves the block.

</details>

## 2. Beginner

Write `parse_amount(text)` yourself: "12.5" gives 1250, and zero, negatives, three decimals and junk are refused. Do not use `float`.

<details>
<summary>Hint 1</summary>

`Decimal(text) * 100`, then check that it is a whole number.

</details>

## 3. Intermediate

Write `top_balances(conn, count)`: the richest accounts, biggest first, ties by id. The count must be a parameter, not pasted into the SQL.

<details>
<summary>Hint 1</summary>

`ORDER BY balance_cents DESC, id LIMIT ?`

</details>

## 4. Intermediate

Add `Bank.close_and_pay_out(account_id, target_id)` which transfers the whole balance and then closes the account, as ONE transaction. Test it with the trigger trick from `test_atomicity.py`.

<details>
<summary>Hint 1</summary>

`transfer` and `close_account` each open their own `with` block. You will need the steps without it.

</details>

## 5. Intermediate

Write `transfer_all_or_nothing(conn, moves)` for a list of `(source, target, cents)`: if any move fails, none of them happens.

<details>
<summary>Hint 1</summary>

One `with conn:` around the whole loop, and raise to leave it.

</details>

## 6. Challenge

Open the same file database from two connections. Show a lost update when both read a balance and then write, and fix it with `BEGIN IMMEDIATE`.

<details>
<summary>Hint 1</summary>

SQLite allows one writer at a time. `BEGIN IMMEDIATE` asks for that right at the start.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
