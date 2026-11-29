# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Call `gst_amount` three ways: position only, name only, and mixed. Predict each answer first.

<details>
<summary>Hint 1</summary>

`gst_amount(1000, 5)`, `gst_amount(price=1000, rate=5)`, `gst_amount(1000, rate=5)`.

</details>

## 2. Beginner

Write `discount(price, percent=10, *, minimum=0)`.

<details>
<summary>Hint 1</summary>

The `*` makes every parameter after it keyword-only.

</details>

## 3. Intermediate

Change `SLABS` to your own three slabs and work out one answer by hand before running it.

<details>
<summary>Hint 1</summary>

Tax each slice at its own rate, as the test comments do.

</details>

## 4. Intermediate

Write `average_of(*numbers)` that raises `ValueError` for no numbers.

<details>
<summary>Hint 1</summary>

`numbers` is a tuple. An empty tuple is falsy.

</details>

## 5. Challenge

Write `power(base, exponent)` that calls itself, with a stop condition for 0 and support for negative exponents.

<details>
<summary>Hint 1</summary>

`power(2, 3)` is `2 * power(2, 2)`.

</details>

<details>
<summary>Hint 2</summary>

A negative exponent is 1 divided by the positive one.

</details>

## 6. Challenge

Write a test that fails if someone changes `add_to_bill` back to `bill=[]`.

<details>
<summary>Hint 1</summary>

Call it twice and check the second answer.

</details>

---

A worked answer to exercises 2, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
