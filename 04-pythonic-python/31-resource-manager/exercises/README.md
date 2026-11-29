# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py` and find the line in each section where the cleanup happens. What would be missing without `with`?

<details>
<summary>Hint 1</summary>

Compare the "normal" and "an error" lines in section 1.

</details>

## 2. Beginner

Write a manager `Indent` that makes `add(text)` indent one level more inside the block.

<details>
<summary>Hint 1</summary>

Increase the level in `__enter__`, decrease in `__exit__`.

</details>

## 3. Intermediate

Rewrite `ManagedResource` as an `@contextmanager` function. Which version is shorter, and which gives you more control?

<details>
<summary>Hint 1</summary>

Remember `try` / `finally` around the `yield`.

</details>

## 4. Intermediate

Write `changed_value(holder, key, new_value)` that restores the old value afterwards, or removes the key if it was new.

<details>
<summary>Hint 1</summary>

A marker object tells "missing" apart from `None`.

</details>

## 5. Intermediate

Write `counted(counter, name)` that adds 1 inside the block and subtracts 1 after.

<details>
<summary>Hint 1</summary>

Nested blocks should reach 2 and come back to 0.

</details>

## 6. Challenge

Make `Transaction` handle nested dicts. A shallow copy is not enough: why? Try `copy.deepcopy`.

<details>
<summary>Hint 1</summary>

Changing an inner list changes it in both copies.

</details>

---

A worked answer to exercises 2, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
