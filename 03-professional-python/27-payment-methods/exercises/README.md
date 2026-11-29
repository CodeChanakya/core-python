# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`, then change the wallet balance to 5000. Which payments change and why?

<details>
<summary>Hint 1</summary>

Follow `process` step by step.

</details>

## 2. Beginner

Print the fees of every method for amounts 100, 1000 and 10000. Which method is cheapest at each?

<details>
<summary>Hint 1</summary>

`total_fees(methods, amount)`.

</details>

## 3. Intermediate

Write `NetBanking(PaymentMethod)` with a flat fee of 10 and a balance. Run the contract tests against it.

<details>
<summary>Hint 1</summary>

Add it to `every_method()` in the tests.

</details>

## 4. Intermediate

Write `GiftCard` with a value that can be spent in several payments and never has a fee.

<details>
<summary>Hint 1</summary>

Copy `Wallet`.

</details>

## 5. Intermediate

Write `cheapest_method(methods, amount)` returning the method with the lowest fee.

<details>
<summary>Hint 1</summary>

It works on every class, including ones you have not written yet. Why?

</details>

## 6. Challenge

Add an abstract `refund(total)` to `PaymentMethod`. What breaks? Fix every class and add a contract test for it.

<details>
<summary>Hint 1</summary>

Run the tests and read each error; they list what is missing.

</details>

---

A worked answer to exercises 3, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
