# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Change the employee, the basic pay and the bonus in `main()` and read the new slip.

<details>
<summary>Hint 1</summary>

They are the first three lines of `main()`.

</details>

## 2. Beginner

Write `annual_net(basic, bonus=0)`: net pay for twelve months.

<details>
<summary>Hint 1</summary>

You already have `net_pay`.

</details>

## 3. Beginner

Change `HRA_PERCENT` to 50. Which tests fail, and why is that good news?

<details>
<summary>Hint 1</summary>

Run `./run.sh --test`. Tests that fail after a change in a rule are doing their job.

</details>

## 4. Intermediate

Write `swap(first, second)` that returns the values the other way round, without a helper variable.

<details>
<summary>Hint 1</summary>

`a, b = b, a`

</details>

## 5. Intermediate

Add a professional-tax deduction of a fixed 200 rupees and show it on the slip.

<details>
<summary>Hint 1</summary>

A constant, a function, a line in `main()`, and a change in `net_pay`. Update the tests.

</details>

## 6. Challenge

Write `raise_basic(basic, percent)`, using `+=`, and show that the caller's own variable does not change.

<details>
<summary>Hint 1</summary>

Numbers cannot be changed, only re-pointed. The function's `basic` is its own name.

</details>

---

A worked answer to exercises 2, 4, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
