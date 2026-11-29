# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add your own values to the `samples` list in `main()` and read the type Python reports.

<details>
<summary>Hint 1</summary>

Try `10 ** 20`, `1e3`, `""` and `range(3)`.

</details>

## 2. Beginner

Write `is_close(a, b)` that says whether two floats are equal within a small tolerance.

<details>
<summary>Hint 1</summary>

`abs(a - b)` is how far apart they are.

</details>

## 3. Beginner

Find the smallest price in paise that `to_paise` rounds differently from `int(float(text) * 100)`.

<details>
<summary>Hint 1</summary>

Try prices ending in `.15`, `.35` and `.57`.

</details>

## 4. Intermediate

Write `exact_total(prices)` that adds prices given as text and returns an exact `Decimal`.

<details>
<summary>Hint 1</summary>

`sum(...)` accepts a second argument: the value to start from. Use `Decimal("0.00")`.

</details>

## 5. Intermediate

Print the shares of a bill with a name next to each: `Asha: 333.34`.

<details>
<summary>Hint 1</summary>

`zip(names, shares)` walks two lists together.

</details>

## 6. Challenge

Write `split_by_weight(total_paise, weights)` that splits a bill in proportion to weights such as 2, 1, 1 and still adds up exactly.

<details>
<summary>Hint 1</summary>

Give each person the whole-paise part first, then hand out what is left, one paisa at a time, to the people with the biggest fractional remainders.

</details>

---

A worked answer to exercises 2, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
