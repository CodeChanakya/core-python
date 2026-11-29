# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add a fourth day of visits and print who came on every day.

<details>
<summary>Hint 1</summary>

Pass the new set to `came_every_day`.

</details>

## 2. Beginner

Write `first_duplicate(items)` that stops at the first repeat.

<details>
<summary>Hint 1</summary>

Keep a `seen` set and test `item in seen` before adding.

</details>

## 3. Intermediate

Write `common_to_all(lists)`, a sorted list of what every list has.

<details>
<summary>Hint 1</summary>

Start from the first list as a set and keep intersecting.

</details>

## 4. Intermediate

Print how many visitors each day had that no other day had.

<details>
<summary>Hint 1</summary>

Subtract the union of the other days.

</details>

## 5. Intermediate

Write `is_pangram(text)`: does it use every letter from a to z?

<details>
<summary>Hint 1</summary>

Build a set of its letters and count them.

</details>

## 6. Challenge

Time `name in big_list` against `name in big_set` for 100,000 names and explain the difference.

<details>
<summary>Hint 1</summary>

Use `time.perf_counter()`. Run it yourself; timings are not stored in the repo.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
