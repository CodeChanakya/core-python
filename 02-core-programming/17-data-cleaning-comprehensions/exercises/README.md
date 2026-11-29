# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Write `only_digits(text)` keeping just the digits of a string.

<details>
<summary>Hint 1</summary>

A generator expression inside `"".join(...)`.

</details>

## 2. Beginner

Turn `adults` into a loop, check the tests still pass, then turn it back.

<details>
<summary>Hint 1</summary>

A comprehension is a loop that builds a list.

</details>

## 3. Intermediate

Write `group_by_length(words)` returning `{length: [words]}`.

<details>
<summary>Hint 1</summary>

Make the keys first, then fill the lists.

</details>

## 4. Intermediate

Write `cleaned_ages(raw)` that turns "17 " into 17 and drops everything that is not a positive whole number.

<details>
<summary>Hint 1</summary>

`strip()` first, then `isdigit()`.

</details>

## 5. Intermediate

Write `pairs_that_sum(numbers, target)` with two `for` clauses.

<details>
<summary>Hint 1</summary>

The second `for` can use `numbers[i + 1:]`.

</details>

## 6. Challenge

Find a comprehension in this program that is better as a loop. Rewrite it and say why.

<details>
<summary>Hint 1</summary>

If you need to read it twice, it is too long.

</details>

---

A worked answer to exercises 1, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
