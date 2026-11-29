# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add `"abs 5"` as a one-word operator to `evaluate`, and add two tests.

<details>
<summary>Hint 1</summary>

Follow the way `sqrt` is handled.

</details>

## 2. Beginner

Change the exponent limit in `apply` from 1000 to 10 and see which tests fail. Why does `10.0 ** 400` give a different message from `2 ** 100000000`?

<details>
<summary>Hint 1</summary>

One is a guard written by us. The other is a Python `OverflowError` that `apply` converts.

</details>

## 3. Intermediate

Write `average(texts)` that ignores texts that are not numbers and raises `ParseError` when none are left.

<details>
<summary>Hint 1</summary>

A `try` inside a loop, with `continue` in the `except`.

</details>

## 4. Intermediate

Write `percentage(part, whole)` raising `MathDomainError` when the whole is zero.

<details>
<summary>Hint 1</summary>

Check the condition yourself, or let `ZeroDivisionError` happen and convert it. Which is clearer?

</details>

## 5. Intermediate

Write a `NegativeAmountError(ValueError)` and `check_amount(amount)` that raises it.

<details>
<summary>Hint 1</summary>

A custom error needs only a class line and a docstring.

</details>

## 6. Challenge

Add a `history` list to `run_line` that records every line and its outcome, using `finally`.

<details>
<summary>Hint 1</summary>

What should be recorded when the line raises?

</details>

---

A worked answer to exercises 3, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
