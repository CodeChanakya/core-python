# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Print the marks of the last three students using a negative slice, and the marks at even positions using a step.

<details>
<summary>Hint 1</summary>

`marks[-3:]` and `marks[::2]`.

</details>

## 2. Beginner

Write `second_highest(marks)` that ignores repeated marks and gives `None` if there is no second one.

<details>
<summary>Hint 1</summary>

`set(marks)` removes repeats; sort it in reverse.

</details>

## 3. Intermediate

Write `remove_all(marks, value)` returning a new list without that value. Do not remove from a list while looping over it.

<details>
<summary>Hint 1</summary>

Build a new list instead of editing the old one.

</details>

## 4. Intermediate

Add `percent_passed(marks, pass_mark=40)` and a test for an empty list.

<details>
<summary>Hint 1</summary>

What should an empty class return? Decide, then write the test.

</details>

## 5. Intermediate

Write `moving_average(marks, window)`: the average of each run of `window` marks.

<details>
<summary>Hint 1</summary>

Slice `marks[start:start + window]` for each start.

</details>

<details>
<summary>Hint 2</summary>

There are `len(marks) - window + 1` starts.

</details>

## 6. Challenge

Write `histogram(marks)` that returns lines such as `90-99: ***`, one per ten-mark band.

<details>
<summary>Hint 1</summary>

`marks // 10` tells you the band.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
