# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Print the first 15 Fibonacci numbers, then the first 15 that are even.

<details>
<summary>Hint 1</summary>

`only(lambda n: n % 2 == 0, fibonacci())`.

</details>

## 2. Beginner

Write `every_nth(stream, n)`, a generator that gives every n-th value.

<details>
<summary>Hint 1</summary>

`enumerate` gives you the position.

</details>

## 3. Intermediate

Write `pairs(stream)` giving overlapping neighbours: (1, 2), (2, 3), (3, 4).

<details>
<summary>Hint 1</summary>

Remember the previous value in a variable.

</details>

## 4. Intermediate

Write `first_over(limit, stream)` returning the first value above the limit, or `None`.

<details>
<summary>Hint 1</summary>

`next(..., None)` with a generator expression.

</details>

## 5. Intermediate

Write `collatz(start)` as a generator that stops after yielding 1.

<details>
<summary>Hint 1</summary>

A bare `return` ends a generator.

</details>

## 6. Challenge

Write `merge_sorted(a, b)` that merges two sorted streams into one sorted stream without building a list.

<details>
<summary>Hint 1</summary>

Hold one value from each and yield the smaller. The standard library has `heapq.merge`, but try yourself first.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
