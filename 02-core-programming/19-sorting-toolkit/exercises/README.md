# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Sort the register by age, oldest first, and print only the names.

<details>
<summary>Hint 1</summary>

`reverse=True`.

</details>

## 2. Beginner

Write `sort_by_last_letter(words)` using a lambda.

<details>
<summary>Hint 1</summary>

`word[-1]` is the last letter.

</details>

## 3. Intermediate

Write `sort_by_two_fields(records, first, second)`.

<details>
<summary>Hint 1</summary>

A key that returns a tuple compares the first item, then the second.

</details>

## 4. Intermediate

Sort the register by marks high to low, then age low to high.

<details>
<summary>Hint 1</summary>

Negate the marks, or sort twice from the least important key to the most.

</details>

## 5. Intermediate

Write `selection_sort(items)` and test it against `sorted` on several lists.

<details>
<summary>Hint 1</summary>

Find the smallest of the unsorted part, swap it to the front.

</details>

## 6. Challenge

Add a `reverse` option to `bubble_sort`, and add a test that equal items keep their order.

<details>
<summary>Hint 1</summary>

Change the `>` into `<`. Is the sort still stable?

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
