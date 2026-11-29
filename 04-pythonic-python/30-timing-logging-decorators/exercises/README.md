# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Decorate a function of your own with `@timed(...)` and a `FakeClock(2)`. Predict the printed time before running.

<details>
<summary>Hint 1</summary>

One reading at the start, one at the end: the difference is the step.

</details>

## 2. Beginner

Write `call_log`, a decorator that keeps every call's arguments and result in `.history`.

<details>
<summary>Hint 1</summary>

Store the list on the wrapper, as `count_calls` does.

</details>

## 3. Intermediate

Write `repeat(times)` that calls the function that many times and returns a list.

<details>
<summary>Hint 1</summary>

Three layers: `repeat`, `decorator`, `wrapper`.

</details>

## 4. Intermediate

Stack `@logged` and `@count_calls` in both orders. What differs in what is recorded?

<details>
<summary>Hint 1</summary>

The one nearest the function runs first.

</details>

## 5. Intermediate

Write `limit_calls(maximum)` that raises `RuntimeError` after that many calls.

<details>
<summary>Hint 1</summary>

`nonlocal` for the counter.

</details>

## 6. Challenge

Make `memoize` also work for keyword arguments. What must you do to build a cache key from them?

<details>
<summary>Hint 1</summary>

A dict is not hashable. A tuple of sorted items is.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
