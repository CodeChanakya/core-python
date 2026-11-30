# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. Section 3 shows `before is not after` after an update. Why does `dataclasses.replace` make a new record, and what does that protect you from?

<details>
<summary>Hint 1</summary>

Look at `@dataclass(frozen=True)`.

</details>

## 2. Beginner

Write `years_between(start, end)`: completed years, so 2020-02-29 to 2021-02-28 is 0. No loops are needed.

<details>
<summary>Hint 1</summary>

Subtract the years, then subtract 1 if `(month, day)` has not been reached.

</details>

## 3. Intermediate

Write `next_anniversary(hired, on)` that returns the first anniversary on or after `on`, treating 29 February as 28 February in a common year.

<details>
<summary>Hint 1</summary>

`date(year, 2, 29)` raises `ValueError` in a common year.

</details>

## 4. Intermediate

Add `EmployeeService.transfer(id, department, manager_id)` that changes both together, or neither. Add tests that run on both stores.

<details>
<summary>Hint 1</summary>

Build one `replace(...)` with both changes, then save once.

</details>

## 5. Intermediate

Write `business_days_between(start, end)`: Monday to Friday days from `start` up to but not including `end`.

<details>
<summary>Hint 1</summary>

`date.weekday()` is 0 for Monday and 5 and 6 for the weekend.

</details>

## 6. Challenge

Add a `history` list to every record (who changed what, on which day) and keep it in the JSON file. A record must never lose its history.

<details>
<summary>Hint 1</summary>

History is part of the frozen record, so `replace` must append, never overwrite.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
