# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add `reset_global()` using `global`, and write a test that checks `visits` is 0 afterwards.

<details>
<summary>Hint 1</summary>

`global visits` then `visits = 0`.

</details>

## 2. Intermediate

Write `make_accumulator(start=0)`: each call adds its argument and returns the running total.

<details>
<summary>Hint 1</summary>

The inner function needs `nonlocal total`.

</details>

## 3. Intermediate

Write `make_adders(numbers)` returning one function per number, without the loop trap.

<details>
<summary>Hint 1</summary>

Bind the value as a default argument.

</details>

## 4. Intermediate

Predict the output of `broken/loop_trap.py`, then run it. Fix it two ways.

<details>
<summary>Hint 1</summary>

A default argument, or a function that returns a function.

</details>

## 5. Challenge

Write `once(function)`: it runs the function the first time and returns that same result forever.

<details>
<summary>Hint 1</summary>

Two `nonlocal` names: a flag and the stored result.

</details>

## 6. Challenge

Write `make_limiter` as a class with `__call__`. What is better, and what is worse, than the closure?

<details>
<summary>Hint 1</summary>

Program 24 introduces classes; return here when you have read it.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
