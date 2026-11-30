# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Read `tests/test_isbn.py` and `starter/library/isbn.py`. Without looking at `src/`, write `check_digit` and `normalize_isbn`, then run `LIBRARY_SRC=starter python3 -m pytest tests/test_isbn.py`.

<details>
<summary>Hint 1</summary>

Weights go 1, 3, 1, 3 from the left. `enumerate` gives you the position.

</details>

## 2. Beginner

Write `check_digit(first12)` as a stand-alone function and compare it with the ISBN printed on the back of any book you own.

<details>
<summary>Hint 1</summary>

`(10 - total % 10) % 10` handles the case where the total is already a multiple of 10.

</details>

## 3. Intermediate

Write `fine_cents(days_late, per_day, cap)`. Test the boundaries: 0, 1, the day the cap is reached, and one day after.

<details>
<summary>Hint 1</summary>

`min(max(days, 0) * per_day, cap)`

</details>

## 4. Intermediate

Build the whole `Library` in `starter/library/service.py`, one test file at a time, in this order: borrow, return and fines, renew, reservations. Run `python3 grade.py` after each file.

<details>
<summary>Hint 1</summary>

Do all the checks before you change anything.

</details>

## 5. Intermediate

Write a `RequestQueue` class (add, position, pop, remove, `len`) that refuses duplicates, and use it for the reservations.

<details>
<summary>Hint 1</summary>

A list is enough. Why is `pop(0)` fine for a library but slow for a million people?

</details>

## 6. Challenge

Grade your finished work with `RUBRIC.md`, with a friend. Then add one feature from the bonus table and write the tests first.

<details>
<summary>Hint 1</summary>

Be harsh with the "refused request leaves no trace" row.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
