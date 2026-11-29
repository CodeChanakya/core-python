# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Add `"yard": 0.9144` to `length.UNITS` and convert 100 yards to metres. Which file did you change? Which file did you not need to change?

<details>
<summary>Hint 1</summary>

Only the dictionary needs a new line.

</details>

## 2. Beginner

Add a `time` module with seconds, minutes and hours, and register it in `core.py`.

<details>
<summary>Hint 1</summary>

Copy `mass.py`, then add one line to `UNIT_GROUPS`.

</details>

## 3. Intermediate

Write `convert_all(value, source, targets)` returning `{unit: result}`.

<details>
<summary>Hint 1</summary>

A dict comprehension over `targets`.

</details>

## 4. Intermediate

Write `best_unit(metres)`: the biggest unit in which the number is at least 1.

<details>
<summary>Hint 1</summary>

Try km, then m, then cm, then mm.

</details>

## 5. Intermediate

Write `try_convert` that returns `None` instead of raising.

<details>
<summary>Hint 1</summary>

`except (UnitError, ValueError)`.

</details>

## 6. Challenge

Run `python -m converter 5 km mile` from `src/`. Then change `__main__.py` so it also prints the usage when there are no arguments.

<details>
<summary>Hint 1</summary>

`cli.run([])` already returns the usage text.

</details>

---

A worked answer to exercises 3, 4, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
