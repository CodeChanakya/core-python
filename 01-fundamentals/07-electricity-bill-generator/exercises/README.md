# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add three more expressions to `operator_tour()`: one with `%`, one with `**` and one with `not`.

<details>
<summary>Hint 1</summary>

Each entry is `("text", value)`. Python works out the value.

</details>

## 2. Beginner

Write `is_leap_year(year)` in one expression using `%`, `and` and `or`.

<details>
<summary>Hint 1</summary>

Divisible by 4, except centuries, unless divisible by 400.

</details>

## 3. Beginner

Change a slab price and predict which tests will fail before you run them.

<details>
<summary>Hint 1</summary>

Only the tests whose numbers are inside or beyond that slab.

</details>

## 4. Intermediate

Write `average_price(units)`: the average paise paid per unit, rounded down. Zero units must not crash.

<details>
<summary>Hint 1</summary>

`//` rounds down. A zero divisor raises `ZeroDivisionError`.

</details>

## 5. Intermediate

Add a second tax of 2% on only the units above 300, and update the tests.

<details>
<summary>Hint 1</summary>

Use the same `min(max(...))` idea.

</details>

## 6. Challenge

Write `units_for_budget(budget_paise)`: the most units the energy charge allows within a budget.

<details>
<summary>Hint 1</summary>

Start from zero and add a unit while the next one still fits.

</details>

<details>
<summary>Hint 2</summary>

A `while` loop keeps going as long as a condition holds.

</details>

---

A worked answer to exercises 2, 4, 6 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
