# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. Which of the four bad products is rejected by a type check, and which by a value check?

<details>
<summary>Hint 1</summary>

Look at `TypeError` and `ValueError` in section 3.

</details>

## 2. Beginner

Write an `Enum` `Priority` with LOW, MEDIUM, HIGH that can be compared with `<`.

<details>
<summary>Hint 1</summary>

Define `__lt__` and compare the `.value` numbers.

</details>

## 3. Intermediate

Write a `Task` dataclass that sorts by priority (highest first), then by title.

<details>
<summary>Hint 1</summary>

A hidden field built in `__post_init__` can hold the sort key.

</details>

## 4. Intermediate

Add an optional `rating` (1 to 5 or `None`) to `Product` and check it in `__post_init__`.

<details>
<summary>Hint 1</summary>

Remember `bool` is also an `int`.

</details>

## 5. Intermediate

Write a `Cart` dataclass that keeps quantities per product name.

<details>
<summary>Hint 1</summary>

`field(default_factory=dict)`.

</details>

## 6. Challenge

Replace the money `int` with `decimal.Decimal`. What has to change in `from_row` and `price`?

<details>
<summary>Hint 1</summary>

Build a Decimal from text, never from a float.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
